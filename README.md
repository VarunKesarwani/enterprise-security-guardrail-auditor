# Enterprise Security Guardrail Auditor

An interview MVP for local, pre-review scanning of Terraform and CloudFormation source. The Python API applies selected AWS rules from the checked-in baseline, stores scan results and human decisions in SQLite, and serves an Angular dashboard (with a dependency-free static fallback). A separate LangChain service can provide advisory explanations when a model provider is configured.

The scanner does not connect to AWS or apply infrastructure changes.

## Run locally (Windows PowerShell)

Run these commands from the repository root. Python 3.11 or newer is required:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .\src\API\security_auditor_api -e .\src\AI\security_assistant
```

Open **Terminal 1** at the repository root to start the advisory assistant. Set the same private local service token in Terminals 1 and 2. Keep the OpenAI key in the process environment; never put it in source control.

```powershell
.\.venv\Scripts\Activate.ps1
$env:SECURITY_AUDITOR_REPO_ROOT = (Get-Location).Path
$env:AI_ASSISTANT_TOKEN = "<same-local-service-token-in-both-terminals>"
$env:AI_MODEL_PROVIDER = "openai"
$env:OPENAI_API_KEY = "<set-your-key-locally>"
# Optional; defaults to gpt-4o-mini
# $env:AI_MODEL = "gpt-4o-mini"
security-auditor-assistant
```

For Ollama, use an installed local model instead: set `AI_MODEL_PROVIDER` to `ollama`, set `OLLAMA_BASE_URL` (default `http://localhost:11434`) and `AI_MODEL` (default `qwen2.5:7b`), and omit `OPENAI_API_KEY`.

Open **Terminal 2** at the repository root for the API:

```powershell
.\.venv\Scripts\Activate.ps1
$env:SECURITY_AUDITOR_REPO_ROOT = (Get-Location).Path
$env:AI_ASSISTANT_URL = "http://127.0.0.1:8091"
$env:AI_ASSISTANT_TOKEN = "<same-local-service-token-in-both-terminals>"
security-auditor-api
```

Open `http://127.0.0.1:5080`. The API binds to loopback by default and serves the built Angular dashboard when `wwwroot/browser/index.html` exists; otherwise it serves the checked-in static preview at `wwwroot/index.html`.

### Angular development server or production bundle (optional)

Install the declared packages once and start the development UI in **Terminal 3**, after the API is running. The dev server proxies `/api` to the Python API at `127.0.0.1:5080`.

```powershell
Set-Location .\src\Web\security-auditor-ui
npm ci
npm start
```

To build the production UI into the API's `wwwroot` directory:

```powershell
npm run build
```

### Local smoke checks

With the API running, check these endpoints in another PowerShell terminal:

```powershell
Invoke-RestMethod http://127.0.0.1:5080/health
Invoke-WebRequest http://127.0.0.1:5080/ | Select-Object StatusCode
Invoke-RestMethod http://127.0.0.1:8091/health
```

## Supported scanner patterns

The scanner uses AWS rule identities and severities from [`rules/aws/baseline.v1.0.4.json`](rules/aws/baseline.v1.0.4.json). Its supported scope is deliberately narrow:

| IaC format | Pattern checked | Baseline rule(s) |
|---|---|---|
| Terraform | Public `aws_s3_bucket` ACL; each false public-access-block setting; missing explicit bucket encryption | `AWS-S3-006` Critical; `AWS-S3-001` Critical; `AWS-S3-002` Critical; `AWS-S3-003` High; `AWS-S3-004` Critical; `AWS-S3-005` High |
| CloudFormation | Public S3 `AccessControl`; false public-access-block settings; missing bucket encryption | Same S3 rule IDs and severities above |
| Terraform | Internet-wide TCP/ALL ingress to SSH port 22 or RDP port 3389 in supported security-group resources | `AWS-EC2-001` Critical; `AWS-EC2-002` Critical |
| CloudFormation | Internet-wide TCP/ALL ingress to SSH port 22 or RDP port 3389 on `AWS::EC2::SecurityGroup` | `AWS-EC2-001` Critical; `AWS-EC2-002` Critical |

Public networks are literal `0.0.0.0/0` or `::/0`. The Terraform parser recognizes `aws_security_group`, `aws_security_group_rule`, and `aws_vpc_security_group_ingress_rule` for the port checks. This is pattern scanning, not a complete Terraform or CloudFormation evaluator.

## Risk-score formula

Each finding contributes points based on the severity in the pinned baseline:

```text
score = min(100, 25 × Critical + 16 × High + 9 × Medium + 4 × Low + 1 × Informational)
```

The score is a deterministic prioritization index, not a probability of compromise. A zero score is not a clean pass if the scan is incomplete: unresolved Terraform values, CloudFormation intrinsics, unsupported resource types, and scans with no recognized resources produce diagnostics and mark the assessment incomplete.

## Data and trust boundaries

- The API accepts source text in the request and scans it in process. SQLite defaults to `data/security-auditor.db`; it stores the scan summary, findings/evidence, and reviewer decision/reason. The submitted source file is not stored as a complete source document.
- The Python API has no authentication. It binds to `127.0.0.1:5080` by default and is intended for local use only. Do not expose it to a network.
- The assistant listens on `127.0.0.1:8091` by default and requires the API-to-assistant bearer token. Its model provider credential is read from the assistant process environment.
- When AI is requested, the assistant reduces and redacts the finding before model context is built, then combines it with retrieved checked-in catalog context. With OpenAI, this sanitized finding/context is sent to the configured OpenAI service; with Ollama, it is sent to the configured Ollama endpoint. Do not send sensitive IaC evidence to a provider unless that destination is approved for it.
- AI output is advisory. It cannot alter persisted findings or apply Terraform/CloudFormation. Approve/reject decisions and reasons are recorded separately in SQLite.
- No cloud credentials or cloud APIs are needed for scanning. No cloud resources were used or provisioned for this MVP's implementation and local checks.

## Known limitations and validation status

- Only the AWS patterns listed above are evaluated. Other resources are reported as not evaluated; they must not be treated as safe.
- Terraform variables, data sources, and interpolations and CloudFormation intrinsic functions are not resolved. Malformed input is rejected with a client error; unresolved and unsupported input is marked incomplete, not clean.
- The SQLite database is local demo storage without encryption, backup, retention controls, tenant isolation, or a migration system. The API is unauthenticated and is not production-hardened.
- The AI assistant supports OpenAI and Ollama, pinned AWS/CIS/approved-mapping retrieval with BM25, secret-like evidence redaction, source identifiers, and unavailable-context notices. Deterministic scan persistence and graceful behavior on assistant failure were checked. A successful live-provider response with citations and unavailable-context notices remains unverified; provider availability/configuration is required for that check.
- The scanner does not deploy, provision, remediate, or mutate cloud resources. Wider AWS/CIS coverage, full IaC evaluation, authentication, multi-user/tenant controls, and production operations are out of scope.

## Interview submission checklist

- [ ] Add the Phase 1 Tagle summary (placeholder; supply the completed summary before submission).
- [x] Keep the focused implementation prompt log in [`prompts.md`](prompts.md).
- [x] Keep the solution walkthrough in [`solution-presentation.md`](solution-presentation.md); distinguish source implementation from live-provider verification.
- [ ] Review the local Git changes, create a GitHub repository, add its remote, and push only after approving the public contents.
