from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path


TEST_DIR = Path(__file__).resolve().parent
REPOSITORY_ROOT = TEST_DIR.parents[3]
sys.path.insert(0, str(TEST_DIR.parents[0]))

from security_auditor_api.scanner import GuardrailScanner  # noqa: E402


FIXTURES = TEST_DIR / "fixtures"


class ScannerFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.scanner = GuardrailScanner(REPOSITORY_ROOT)
        baseline = json.loads((REPOSITORY_ROOT / "rules/aws/baseline.v1.0.4.json").read_text(encoding="utf-8"))
        cls.severities = {
            rule["ruleId"]: rule["metadata"]["severity"].title()
            for rule in baseline["rules"]
        }

    def scan_fixture(self, iac_format: str, name: str) -> dict:
        path = FIXTURES / iac_format / name
        return self.scanner.scan(iac_format, path.read_text(encoding="utf-8"))

    def assert_baseline_findings(self, result: dict, expected_ids: set[str]) -> None:
        self.assertEqual(expected_ids, {finding["ruleId"] for finding in result["findings"]})
        for finding in result["findings"]:
            with self.subTest(ruleId=finding["ruleId"]):
                self.assertEqual(self.severities[finding["ruleId"]], finding["severity"])

    def test_terraform_public_s3_and_open_ssh_use_baseline_rules(self) -> None:
        result = self.scan_fixture("terraform", "risky.tf")
        self.assertTrue(result["isComplete"])
        self.assert_baseline_findings(result, {
            "AWS-S3-001", "AWS-S3-002", "AWS-S3-003", "AWS-S3-004", "AWS-S3-006", "AWS-EC2-001",
        })

    def test_cloudformation_public_s3_and_open_ssh_use_baseline_rules(self) -> None:
        result = self.scan_fixture("cloudformation", "risky.yaml")
        self.assertTrue(result["isComplete"])
        self.assert_baseline_findings(result, {
            "AWS-S3-001", "AWS-S3-002", "AWS-S3-003", "AWS-S3-004", "AWS-S3-006", "AWS-EC2-001",
        })

    def test_clean_fixtures_are_complete_and_have_no_findings(self) -> None:
        for iac_format, filename in (("terraform", "clean.tf"), ("cloudformation", "clean.yaml")):
            with self.subTest(iac_format=iac_format):
                result = self.scan_fixture(iac_format, filename)
                self.assertTrue(result["isComplete"])
                self.assertEqual([], result["diagnostics"])
                self.assertEqual([], result["findings"])

    def test_malformed_fixtures_are_rejected(self) -> None:
        for iac_format, filename in (("terraform", "malformed.tf"), ("cloudformation", "malformed.yaml")):
            with self.subTest(iac_format=iac_format):
                with self.assertRaisesRegex(ValueError, "parse failed"):
                    self.scan_fixture(iac_format, filename)

    def test_terraform_dynamic_values_are_incomplete(self) -> None:
        result = self.scan_fixture("terraform", "dynamic.tf")
        self.assertFalse(result["isComplete"])
        self.assertIn("DynamicValueNotEvaluated", {item["code"] for item in result["diagnostics"]})

    def test_cloudformation_short_and_long_intrinsics_are_incomplete(self) -> None:
        result = self.scan_fixture("cloudformation", "dynamic.yaml")
        self.assertFalse(result["isComplete"])
        self.assertIn("IntrinsicNotEvaluated", {item["code"] for item in result["diagnostics"]})

    def test_unsupported_resource_types_are_incomplete(self) -> None:
        for iac_format, filename in (("terraform", "unsupported.tf"), ("cloudformation", "unsupported.yaml")):
            with self.subTest(iac_format=iac_format):
                result = self.scan_fixture(iac_format, filename)
                self.assertFalse(result["isComplete"])
                self.assertIn("ResourceTypeNotEvaluated", {item["code"] for item in result["diagnostics"]})


if __name__ == "__main__":
    unittest.main()
