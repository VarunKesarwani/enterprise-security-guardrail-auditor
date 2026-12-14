# Task prompts for completing the interview MVP today

Use these in order, one prompt per turn, in the same AI coding agent. The repo root is `enterprise-security-guardrail-auditor/`.

## Shared operating instruction

Paste this instruction before the sequence, or prepend it to each prompt:

> Work only in the focused `enterprise-security-guardrail-auditor` repository. You are the coding agent; make the code changes yourself and do not ask me to edit code manually. Keep the solution within the challenge scope: Python API-first, SQLite, Terraform/CloudFormation, selected AWS public-S3 and open-SSH/RDP patterns, risk dashboard, and advisory AI with human review. Reuse existing code and avoid unrelated platform features. Never provision, modify, or delete cloud resources. Do not claim a feature works unless you run the relevant check and show its result. After this turn, append my exact prompt to `prompts.md` and report elapsed time.

## Prompt 1 — Prepare the runtime

> Inspect the Python API and LangChain assistant projects in this repo. Set up one Python 3.11+ virtual environment and install the declared editable packages. Then start both local services and confirm `/health` plus the dashboard root load. Keep credentials in environment variables; ask me only for a missing provider choice or credential configuration, never for a secret in chat. If package access is blocked, report the exact blocked command and continue with source-level work without trying to bypass the restriction. Do not run cloud operations.

**Done when:** API and assistant start locally, health succeeds, and the UI loads; otherwise provide the precise blocker and a fallback path.

## Prompt 2 — Close scanner coverage for the challenge patterns

> Inspect `src/API/security_auditor_api/security_auditor_api/scanner.py` and its current behavior. Add or correct focused fixtures and automated checks for Terraform and CloudFormation examples covering public S3 ACL/public-access settings, internet-open SSH, a clean example, malformed input, and dynamic Terraform/CloudFormation intrinsic values. Keep rule IDs and severities tied to `rules/aws/baseline.v1.0.4.json`. Unsupported resource types or unresolved values must be reported as incomplete, never as a clean pass. Do not broaden scope beyond the challenge. Run only these focused scanner checks and report each result.

**Done when:** the high-risk examples produce the expected findings, clean samples have no findings, and malformed/dynamic/unsupported cases are not represented as complete clean scans.

## Prompt 3 — Verify the API and SQLite workflow

> Inspect `src/API/security_auditor_api/security_auditor_api/app.py` and `src/API/security_auditor_api/security_auditor_api/store.py`. Complete only the scan lifecycle needed for the demo: submit Terraform/CloudFormation source, persist scan/findings/score, list history, load a scan, and persist an approve/reject decision with reviewer and reason. Ensure invalid input returns a clear client error, unknown finding IDs return not-found, and a restart preserves scan/review data. Add focused API/storage checks, run them, and report results. Do not add authentication, cloud storage, queues, or unrelated enterprise services to this interview MVP.

**Done when:** the endpoints work against a temporary SQLite database and a decision remains visible after reopening the database.

## Prompt 4 — Make the LangChain advice path demo-ready

> Inspect the existing assistant under `src/AI/security_assistant/` and the API-to-assistant call. Do not rebuild the assistant. Verify that a stored finding reaches the authenticated assistant, uses the pinned AWS rule/CIS control/approved-mapping BM25 retrieval, redacts secret-like evidence, and returns source IDs plus unavailable-context notices. Verify model failure leaves deterministic scan results intact, and AI cannot change findings or apply IaC. Fix only gaps found, then run focused assistant/API checks with a configured OpenAI or Ollama provider. Never print secrets; if provider configuration is absent, report that live-AI validation remains blocked.

**Done when:** one explanation contains valid retrieved citations, a secret-like sample is redacted, and a simulated assistant failure does not change scan results.

## Prompt 5 — Build and connect the Angular dashboard

> Inspect `src/Web/security-auditor-ui/` and the static preview in `src/API/SecurityAuditor.API/wwwroot/`. Install the declared Angular packages and build the Angular app into the Python API's static UI directory. Keep the screen focused on source submission, findings/evidence/severity, risk score and history, AI explanation with citations, and approve/reject with reason. Confirm it uses the Python API routes. Do not replace a working fallback unless the Angular build succeeds. If npm access is blocked, leave the static preview intact and report the blocker. Run the Angular production build and report its result.

**Done when:** the compiled Angular dashboard loads from the Python API and completes the scan-to-review flow, or the fallback is clearly documented with the exact build blocker.

## Prompt 6 — Run the end-to-end acceptance pass

> With the local API, SQLite database, assistant, and chosen UI running, execute the challenge acceptance pass: risky Terraform, risky CloudFormation, clean examples for both formats, malformed/dynamic input, risk score bounds, history after restart, approval/rejection persistence, cited AI advice, unavailable-context response, and graceful AI-provider failure. Fix defects in the focused repo and rerun the affected checks. Do not validate against real cloud accounts or provision infrastructure. Produce a concise pass/fail table and state any remaining limitation.

**Done when:** all core challenge behaviors pass or each failing item has a specific, reproducible blocker. Do not describe the project as validated if any required behavior has not been exercised.

## Prompt 7 — Final submission package

> Review the focused repo for interview readiness. Update the README with exact run commands, supported patterns, risk-score formula, data boundaries, and known limitations. Check `prompts.md` for the full prompt audit and `solution-presentation.md` for claims that match only verified behavior. Add a placeholder checklist item for my Phase 1 Tagle summary if it is not present. Confirm no cloud resources were used. Check local Git status and summarize what must be done to publish a public GitHub repo. Do not create a remote or push code unless I explicitly authorize that external action.

**Done when:** docs match validated behavior, required candidate-owned submission items are clearly listed, local repository status is clean, and publishing is either authorized and completed or clearly left to me.
