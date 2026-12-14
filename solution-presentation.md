# Enterprise Security Guardrail Auditor
## Interview solution deck (Markdown)

### Slide 1 — Problem and outcome

Infrastructure-as-code changes can accidentally expose storage or management ports. This local auditor accepts Terraform and CloudFormation source for local review and gives the reviewer a prioritized risk view. It is not connected to a deployment pipeline or cloud account.

**Chosen challenge:** Project 2, Enterprise Security Guardrail Auditor.

### Slide 2 — Focused architecture

- Python JSON API accepts IaC source and returns a scan assessment.
- Python HCL/YAML parsers extract selected AWS resources.
- A versioned AWS baseline supplies rule identity, rationale, severity, and remediation.
- SQLite stores scans, findings, and human review decisions.
- Angular dashboard and static fallback display findings, severity, score, and saved scan history.

### Slide 3 — Scan and risk flow

`IaC input → parse resources → evaluate selected rules → normalize findings → calculate weighted score → persist to SQLite → show dashboard`

The demo score assigns 25/16/9/4/1 points to Critical/High/Medium/Low/Informational findings and caps the index at 100. The score is deterministic and is not a probability of breach.

### Slide 4 — AI advice and human review

- The assistant source uses BM25 retrieval over the pinned AWS rules, CIS controls, and approved mappings.
- Finding content is bounded and secret-like evidence is redacted before model context is built.
- Its structured response includes source references and unavailable-context notices.
- A reviewer approves or rejects a suggestion with a reason.
- Neither AI nor the review action changes the deterministic scan result or applies infrastructure changes.

**Validation boundary:** API/storage checks confirm graceful assistant failure leaves deterministic findings unchanged. A successful live-provider response containing citations and unavailable-context notices has not yet been verified.

### Slide 5 — Demo boundaries and next validation

- The MVP checks selected literal public S3 ACL/public-access settings and internet-open SSH/RDP patterns in Terraform and CloudFormation, using AWS baseline `1.0.4`.
- Dynamic Terraform values, CloudFormation intrinsic functions, and unsupported resource types are reported as incomplete.
- Scan, history, score, and review persistence were exercised with focused local API/storage checks; the dashboard was exercised against saved scans.
- The API is unauthenticated and intended for localhost. Successful live AI advice remains unverified until a working model provider is configured and checked.
- No cloud account or resource was used or provisioned for this implementation or its checks.
