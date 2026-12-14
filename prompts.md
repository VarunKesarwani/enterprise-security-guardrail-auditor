# Focused Implementation Prompt Log

This log keeps the prompts that directed implementation, validation, and documentation of the focused Enterprise Security Guardrail Auditor MVP. It omits unrelated planning, interview-timing, credential-help, and repository-publishing conversations.

## 1. Scope and safety

> Work only in the focused `enterprise-security-guardrail-auditor` repository. You are the coding agent; make the code changes yourself and do not ask me to edit code manually. Keep the solution within the challenge scope: Python API-first, SQLite, Terraform/CloudFormation, selected AWS public-S3 and open-SSH/RDP patterns, risk dashboard, and advisory AI with human review. Reuse existing code and avoid unrelated platform features. Never provision, modify, or delete cloud resources. Do not claim a feature works unless you run the relevant check and show its result. After this turn, append my exact prompt to `prompts.md` and report elapsed time.

## 2. Local setup

> Inspect the Python API and LangChain assistant projects in this repo. Set up one Python 3.11+ virtual environment and install the declared editable packages. Then start both local services and confirm /health plus the dashboard root load. Keep credentials in environment variables; ask me only for a missing provider choice or credential configuration, never for a secret in chat. If package access is blocked, report the exact blocked command and continue with source-level work without trying to bypass the restriction. Do not run cloud operations.

## 3. Scanner rules and fixtures

> Inspect src/API/security_auditor_api/scanner.py and its current behavior. Add or correct focused fixtures and automated checks for Terraform and CloudFormation examples covering public S3 ACL/public-access settings, internet-open SSH, a clean example, malformed input, and dynamic Terraform/CloudFormation intrinsic values. Keep rule IDs and severities tied to rules/aws/baseline.v1.0.4.json. Unsupported resource types or unresolved values must be reported as incomplete, never as a clean pass. Do not broaden scope beyond the challenge. Run only these focused scanner checks and report each result.

## 4. Scan and review lifecycle

> Inspect src/API/security_auditor_api/app.py and store.py. Complete only the scan lifecycle needed for the demo: submit Terraform/CloudFormation source, persist scan/findings/score, list history, load a scan, and persist an approve/reject decision with reviewer and reason. Ensure invalid input returns a clear client error, unknown finding IDs return not-found, and a restart preserves scan/review data. Add focused API/storage checks, run them, and report results. Do not add authentication, cloud storage, queues, or unrelated enterprise services to this interview MVP.

## 5. Advisory assistant integration

> Inspect the existing assistant under src/AI/security_assistant/ and the API-to-assistant call. Do not rebuild the assistant. Verify that a stored finding reaches the authenticated assistant, uses the pinned AWS rule/CIS control/approved-mapping BM25 retrieval, redacts secret-like evidence, and returns source IDs plus unavailable-context notices. Verify model failure leaves deterministic scan results intact, and AI cannot change findings or apply IaC. Fix only gaps found, then run focused assistant/API checks with a configured OpenAI or Ollama provider. Never print secrets; if provider configuration is absent, report that live-AI validation remains blocked.

## 6. Dashboard build and routes

> Inspect src/Web/security-auditor-ui/ and the static preview in src/API/SecurityAuditor.API/wwwroot/. Install the declared Angular packages and build the Angular app into the Python API's static UI directory. Keep the screen focused on source submission, findings/evidence/severity, risk score and history, AI explanation with citations, and approve/reject with reason. Confirm it uses the Python API routes. Do not replace a working fallback unless the Angular build succeeds. If npm access is blocked, leave the static preview intact and report the blocker. Run the Angular production build and report its result.

## 7. Acceptance pass

> With the local API, SQLite database, assistant, and chosen UI running, execute the challenge acceptance pass: risky Terraform, risky CloudFormation, clean examples for both formats, malformed/dynamic input, risk score bounds, history after restart, approval/rejection persistence, cited AI advice, unavailable-context response, and graceful AI-provider failure. Fix defects in the focused repo and rerun the affected checks. Do not validate against real cloud accounts or provision infrastructure. Produce a concise pass/fail table and state any remaining limitation.

## 8. UI fixes and usability

> Angular App error
>
> Http failure response for http\://localhost:4200/api/demo/scan: 404 Not Found

> Can we have view open a component where we have recent scan as scrolling down is confusing. else on click of view scroll page to findings place

## 9. Documentation and readiness

> Review the focused repo for interview readiness. Update the README with exact run commands, supported patterns, risk-score formula, data boundaries, and known limitations. Check `prompts.md` for the full prompt audit and `solution-presentation.md` for claims that match only verified behavior. Add a placeholder checklist item for my Phase 1 Tagle summary if it is not present. Confirm no cloud resources were used. Check local Git status and summarize what must be done to publish a public GitHub repo. Do not create a remote or push code unless I explicitly authorize that external action.
