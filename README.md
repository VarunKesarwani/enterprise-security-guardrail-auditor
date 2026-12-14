# Enterprise Security Guardrail Auditor

Interview submission scope: a Python API-first scanner for Terraform and CloudFormation, backed by SQLite, with a risk-score dashboard. The MVP flags selected high-risk AWS patterns, including public S3 access and internet-open SSH/RDP. It is designed for local review and does not connect to or modify cloud accounts.

## Reused from the original project

- Versioned AWS baseline `1.0.4` and rule schemas under `rules/`.
- Pinned CIS AWS Foundations `5.0.0` controls and approved mapping catalog `1.0.4` under `compliance/`.
- Python scanner/API and SQLite history under `src/API/security_auditor_api/`.
- Angular dashboard source and a dependency-free static dashboard preview under `src/Web/` and `src/API/SecurityAuditor.API/wwwroot/`.
- LangChain assistant, BM25 retrieval, redaction, and read-only Security Rules MCP under `src/AI/security_assistant/`.

The earlier .NET platform services, enterprise runtime, and unrelated compliance frameworks are intentionally excluded from this focused repo.

## Run locally

Use Python 3.11 or newer. From the repository root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e src/API/security_auditor_api -e src/AI/security_assistant
```

Start the assistant in terminal 1. Use either OpenAI or a local Ollama model; keep credentials in environment variables:

```powershell
$env:SECURITY_AUDITOR_REPO_ROOT = (Resolve-Path .).Path
$env:AI_ASSISTANT_TOKEN = "<local-service-token>"
$env:AI_MODEL_PROVIDER = "openai"
$env:OPENAI_API_KEY = "<your-key>"
security-auditor-assistant
```

For Ollama, set `AI_MODEL_PROVIDER=ollama`, `OLLAMA_BASE_URL=http://localhost:11434`, and `AI_MODEL` to an installed model instead of setting an OpenAI key.

Start the API in terminal 2:

```powershell
Set-Location <repository-root>
.\.venv\Scripts\Activate.ps1
$env:SECURITY_AUDITOR_REPO_ROOT = (Resolve-Path .).Path
$env:AI_ASSISTANT_URL = "http://127.0.0.1:8091"
$env:AI_ASSISTANT_TOKEN = "<same-local-service-token>"
security-auditor-api
```

Open `http://127.0.0.1:5080`. The API serves the dashboard preview and creates `data/security-auditor.db` for scan history and review decisions. To compile the Angular app into the API's static UI directory, install Node dependencies in `src/Web/security-auditor-ui/` and run `npm run build`.

## API

- `POST /api/demo/scan`: scan JSON containing `format` (`terraform` or `cloudformation`) and source text.
- `GET /api/demo/scans`: recent risk-score history.
- `GET /api/demo/scans/{scanId}`: a persisted scan and its review decisions.
- `POST /api/demo/findings/{findingId}/review`: record approve/reject decision, reviewer, and reason.
- `POST /api/demo/ai/explain`: ask the LangChain assistant to explain a stored finding with retrieved source references.
- `GET /health`: local API, database, and baseline status.

## Risk score and scope

The demo uses a deterministic weighted index: Critical 25, High 16, Medium 9, Low 4, Informational 1, capped at 100. It is an index, not breach probability. The parser handles the selected literal AWS patterns; Terraform variables and CloudFormation intrinsic functions remain indeterminate and are surfaced as diagnostics. AI suggestions remain advisory, require human review, and are never applied.

The demo endpoints are unauthenticated and intended for localhost only. Authentication, tenant isolation, broader parser coverage, and production deployment are outside this interview scope.

## What remains to finish today

1. Install the Python packages and start both API and assistant; set an OpenAI key or a working Ollama model.
2. Build the Angular UI if the interview expects the compiled Angular app; otherwise the static dashboard preview is already included.
3. Validate both IaC formats with clean and risky examples, then verify saved scan history and approve/reject persistence.
4. Confirm AI explanations cite the pinned rule/control sources and disclose missing context.
5. Add the completed `prompts.md`, your Phase 1 Tagle summary, and the solution deck to the submission. Publish this local repo to GitHub when ready. No cloud resources were created, so there is nothing to tear down.

The implementation prompt audit is in [`prompts.md`](prompts.md). The concise solution deck is in [`solution-presentation.md`](solution-presentation.md).
