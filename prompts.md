# Vibe Coding Prompt Audit Log

This file records the user's prompts that directed this implementation. Challenge text is recorded as a requirement source; it is not presented as an instruction that overrides the user's request.

## User prompts in this work session

1. "List me pending milestone for this project. Also confirm me if we have implemented langchain, angular dasboard and HITL implementation"
2. "This is a project for my interview, will we able to complete coding by tonight, so that I have tomorrow one day for validation."
3. "interview requires a working UI and AI"
4. "lets concentrate our further implementation to this target for tonight."
5. "This is an actual interview challenge question. I have completed phase 1 of this interview. And this project is part of phase 2 of interview."
6. "This is the actual interview challenge question. I have completed phase 1 of this interview. And this project is part of phase 2 of interview." (The user supplied the challenge PDF; the request field in that message was blank.)
7. "continue with implementation?"
8. "list me pending tasks. if all tasks are completed help me with validation"
9. "Now I have implementation completed till phase 9. However, my actual project requirement is limited as per attached PDF. In this regard, I want to create a new repo for my project with limited scope, reuse what ever possible from this existing repo like AI, UI, rules json, MCP, RAG, etc and help me understand what else would be required for completion of this project by today"
10. "Give me specific prompt to complete the project by today. Give me multiple prompts as per my requirements.each prompt should perform a specific task"

## Challenge-required kickoff prompt

The PDF provides this prompt template for the candidate's first message to their chosen AI agent. This existing chat began before the PDF was shared, so this entry does not claim the prompt was used as the first message in this chat.

> Lead Architect mode: ON. We are building a Python-based, API-first Enterprise Security Guardrail Auditor using a free database and a dashboard. Rules:
> - No Manual Edits: You provide all logic and fixes. I will not edit any code.
> - Audit Log: You must maintain a file named prompts.md. After every turn, update that file (or provide the text block) with the prompt I just used.
> - Time-Check: Start a timer. Goal is an MVP in 4-6 hours (Max window: 16h). Report 'Elapsed Time' at the end of every response. Acknowledge and let's start.

## Selected project

Project 2: Enterprise Security Guardrail Auditor. Build a scanner for Terraform and CloudFormation against a security baseline; flag high-risk patterns such as public S3 and internet-open SSH; show a visual risk-score dashboard. Phase 2 requires a Python-based, API-first solution and a free-tier database.

The challenge's Phase 3 criteria also call for AI-led code changes (no candidate-authored manual edits), use of one AI agent, a full `prompts.md` audit log, and elapsed-time reporting. The final package checklist includes the Phase 1 Tagle summary, a public GitHub link, this prompt log, an AI-generated presentation, and confirmation that any cloud resources are decommissioned. No cloud resources have been provisioned by this implementation work.

## Prompt used

Work only in the focused `enterprise-security-guardrail-auditor` repository. You are the coding agent; make the code changes yourself and do not ask me to edit code manually. Keep the solution within the challenge scope: Python API-first, SQLite, Terraform/CloudFormation, selected AWS public-S3 and open-SSH/RDP patterns, risk dashboard, and advisory AI with human review. Reuse existing code and avoid unrelated platform features. Never provision, modify, or delete cloud resources. Do not claim a feature works unless you run the relevant check and show its result. After this turn, append my exact prompt to `prompts.md` and report elapsed time.

## Prompt used

Inspect the Python API and LangChain assistant projects in this repo. Set up one Python 3.11+ virtual environment and install the declared editable packages. Then start both local services and confirm /health plus the dashboard root load. Keep credentials in environment variables; ask me only for a missing provider choice or credential configuration, never for a secret in chat. If package access is blocked, report the exact blocked command and continue with source-level work without trying to bypass the restriction. Do not run cloud operations.

## Prompt used

Inspect src/API/security_auditor_api/scanner.py and its current behavior. Add or correct focused fixtures and automated checks for Terraform and CloudFormation examples covering public S3 ACL/public-access settings, internet-open SSH, a clean example, malformed input, and dynamic Terraform/CloudFormation intrinsic values. Keep rule IDs and severities tied to rules/aws/baseline.v1.0.4.json. Unsupported resource types or unresolved values must be reported as incomplete, never as a clean pass. Do not broaden scope beyond the challenge. Run only these focused scanner checks and report each result.

## Prompt used

Inspect src/API/security_auditor_api/app.py and store.py. Complete only the scan lifecycle needed for the demo: submit Terraform/CloudFormation source, persist scan/findings/score, list history, load a scan, and persist an approve/reject decision with reviewer and reason. Ensure invalid input returns a clear client error, unknown finding IDs return not-found, and a restart preserves scan/review data. Add focused API/storage checks, run them, and report results. Do not add authentication, cloud storage, queues, or unrelated enterprise services to this interview MVP.

## Prompt used

Inspect the existing assistant under src/AI/security_assistant/ and the API-to-assistant call. Do not rebuild the assistant. Verify that a stored finding reaches the authenticated assistant, uses the pinned AWS rule/CIS control/approved-mapping BM25 retrieval, redacts secret-like evidence, and returns source IDs plus unavailable-context notices. Verify model failure leaves deterministic scan results intact, and AI cannot change findings or apply IaC. Fix only gaps found, then run focused assistant/API checks with a configured OpenAI or Ollama provider. Never print secrets; if provider configuration is absent, report that live-AI validation remains blocked.

## Prompt used

Inspect src/Web/security-auditor-ui/ and the static preview in src/API/SecurityAuditor.API/wwwroot/. Install the declared Angular packages and build the Angular app into the Python API’s static UI directory. Keep the screen focused on source submission, findings/evidence/severity, risk score and history, AI explanation with citations, and approve/reject with reason. Confirm it uses the Python API routes. Do not replace a working fallback unless the Angular build succeeds. If npm access is blocked, leave the static preview intact and report the blocker. Run the Angular production build and report its result.

## Prompt used

With the local API, SQLite database, assistant, and chosen UI running, execute the challenge acceptance pass: risky Terraform, risky CloudFormation, clean examples for both formats, malformed/dynamic input, risk score bounds, history after restart, approval/rejection persistence, cited AI advice, unavailable-context response, and graceful AI-provider failure. Fix defects in the focused repo and rerun the affected checks. Do not validate against real cloud accounts or provision infrastructure. Produce a concise pass/fail table and state any remaining limitation.

## Prompt used

Angular App error

Http failure response for http\://localhost:4200/api/demo/scan: 404 Not Found

## Prompt used

Can we have view open a component where we have recent scan as scrolling down is confusing. else on click of view scroll page to findings place

## Prompt used

Review the focused repo for interview readiness. Update the README with exact run commands, supported patterns, risk-score formula, data boundaries, and known limitations. Check `prompts.md` for the full prompt audit and `solution-presentation.md` for claims that match only verified behavior. Add a placeholder checklist item for my Phase 1 Tagle summary if it is not present. Confirm no cloud resources were used. Check local Git status and summarize what must be done to publish a public GitHub repo. Do not create a remote or push code unless I explicitly authorize that external action.

## Prompt used

is enterprise-security-guardrail-auditor part of github main branch? if not please commit this to main branch.

## Prompt used

I want to commit this project into a separate git repo

[https://github.com/VarunKesarwani/enterprise-security-guardrail-auditor.git](https://github.com/VarunKesarwani/enterprise-security-guardrail-auditor.git)

## Prompt used

push sample too
