from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch


TEST_DIR = Path(__file__).resolve().parent
REPOSITORY_ROOT = TEST_DIR.parents[3]
sys.path.insert(0, str(TEST_DIR.parents[0]))

# The API module initializes a default store at import time. Keep that
# initialization outside the checkout; each test uses its own database below.
_bootstrap_dir = tempfile.TemporaryDirectory(prefix="security-auditor-api-import-")
os.environ["SECURITY_AUDITOR_REPO_ROOT"] = str(REPOSITORY_ROOT)
os.environ["SECURITY_AUDITOR_DB"] = str(Path(_bootstrap_dir.name) / "bootstrap.db")

import security_auditor_api.app as api_module  # noqa: E402
from security_auditor_api.scanner import GuardrailScanner  # noqa: E402
from security_auditor_api.store import ScanStore  # noqa: E402


FIXTURES = TEST_DIR / "fixtures"


class ApiLifecycleTests(unittest.TestCase):
    def setUp(self) -> None:
        self.database_dir = tempfile.TemporaryDirectory(prefix="security-auditor-api-test-")
        self.database_path = Path(self.database_dir.name) / "scan-history.db"
        api_module.store = ScanStore(self.database_path)
        api_module.scanner = GuardrailScanner(REPOSITORY_ROOT)
        self._start_server()

    def tearDown(self) -> None:
        self._stop_server()
        self.database_dir.cleanup()

    def _start_server(self) -> None:
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), api_module.ApiHandler)
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = f"http://127.0.0.1:{self.server.server_port}"

    def _stop_server(self) -> None:
        if getattr(self, "server", None) is not None:
            self.server.shutdown()
            self.thread.join(timeout=5)
            self.server.server_close()
            self.server = None

    def _request(self, method: str, path: str, payload: object | bytes | None = None) -> tuple[int, object]:
        if isinstance(payload, bytes):
            body = payload
        elif payload is not None:
            body = json.dumps(payload).encode("utf-8")
        else:
            body = None
        request = urllib.request.Request(
            self.base_url + path,
            data=body,
            method=method,
            headers={"Content-Type": "application/json"} if body is not None else {},
        )
        try:
            with urllib.request.urlopen(request, timeout=5) as response:
                return response.status, json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as error:
            return error.code, json.loads(error.read().decode("utf-8"))

    def test_scan_history_findings_score_and_review_survive_restart(self) -> None:
        scans = []
        review_inputs = (("Approved", "Reviewed as expected", "Reviewer One"),
                         ("Rejected", "Evidence requires follow-up", "Reviewer Two"))
        for iac_format, filename in (("terraform", "risky.tf"), ("cloudformation", "risky.yaml")):
            source = (FIXTURES / iac_format / filename).read_text(encoding="utf-8")
            status, scan = self._request("POST", "/api/demo/scan", {"format": iac_format, "source": source})
            self.assertEqual(200, status)
            self.assertGreater(scan["findingCount"], 0)
            self.assertGreater(scan["riskScore"], 0)
            self.assertLessEqual(scan["riskScore"], 100)
            scans.append(scan)

        status, history = self._request("GET", "/api/demo/scans")
        self.assertEqual(200, status)
        self.assertEqual({scan["scanId"] for scan in scans}, {item["scanId"] for item in history})
        self.assertEqual({"terraform", "cloudformation"}, {item["format"] for item in history})

        for scan, (decision, reason, reviewer) in zip(scans, review_inputs, strict=True):
            finding_id = scan["findings"][0]["id"]
            status, review = self._request(
                "POST", f"/api/demo/findings/{finding_id}/review",
                {"decision": decision, "reviewer": reviewer, "reason": reason},
            )
            self.assertEqual(200, status)
            self.assertEqual(decision, review["decision"])
            self.assertEqual(reviewer, review["reviewer"])
            self.assertEqual(reason, review["reason"])

        self._stop_server()
        api_module.store = ScanStore(self.database_path)
        self._start_server()

        for scan, (decision, reason, reviewer) in zip(scans, review_inputs, strict=True):
            status, persisted = self._request("GET", f"/api/demo/scans/{scan['scanId']}")
            self.assertEqual(200, status)
            self.assertEqual(scan["riskScore"], persisted["riskScore"])
            finding = next(item for item in persisted["findings"] if item["id"] == scan["findings"][0]["id"])
            self.assertEqual(decision, finding["reviewStatus"])
            self.assertEqual({"decision": decision, "reviewer": reviewer, "reason": reason},
                             {key: finding["review"][key] for key in ("decision", "reviewer", "reason")})

    def test_invalid_scan_and_review_inputs_return_client_errors(self) -> None:
        cases = (
            {"format": ["terraform"], "source": "resource \"x\" \"y\" {}"},
            {"format": "terraform", "source": ["not source text"]},
        )
        for payload in cases:
            with self.subTest(payload=payload):
                status, body = self._request("POST", "/api/demo/scan", payload)
                self.assertEqual(400, status)
                self.assertTrue(body.get("error") or body.get("detail"))

        status, body = self._request("POST", "/api/demo/scan", b"{invalid json")
        self.assertEqual(400, status)
        self.assertIn("valid JSON", body.get("error", ""))

        unknown_finding = "00000000-0000-0000-0000-000000000000"
        status, _ = self._request(
            "POST", f"/api/demo/findings/{unknown_finding}/review",
            {"decision": "Approved", "reviewer": "Reviewer", "reason": "Reviewed"},
        )
        self.assertEqual(404, status)

        status, body = self._request(
            "POST", f"/api/demo/findings/{unknown_finding}/review",
            {"decision": ["Approved"], "reviewer": "Reviewer", "reason": "Reviewed"},
        )
        self.assertEqual(400, status)
        self.assertIn("Decision must be", body.get("error", ""))

    def test_assistant_failure_keeps_persisted_deterministic_scan_unchanged(self) -> None:
        source = (FIXTURES / "terraform" / "risky.tf").read_text(encoding="utf-8")
        status, scan = self._request("POST", "/api/demo/scan", {"format": "terraform", "source": source})
        self.assertEqual(200, status)
        finding = scan["findings"][0]
        before = (scan["riskScore"], [(item["ruleId"], item["evidence"]) for item in scan["findings"]])

        with patch.object(api_module.ApiHandler, "_ask_assistant", side_effect=RuntimeError("simulated provider failure")):
            status, unavailable = self._request(
                "POST", "/api/demo/ai/explain", {"finding": {"id": finding["id"]}},
            )
        self.assertEqual(503, status)
        self.assertTrue(unavailable.get("detail"))
        self.assertNotIn("Traceback", unavailable["detail"])

        status, persisted = self._request("GET", f"/api/demo/scans/{scan['scanId']}")
        self.assertEqual(200, status)
        after = (persisted["riskScore"], [(item["ruleId"], item["evidence"]) for item in persisted["findings"]])
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
