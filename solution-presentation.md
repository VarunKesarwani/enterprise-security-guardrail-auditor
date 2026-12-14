# Enterprise Security Guardrail Auditor
## Interview solution deck (Markdown)

### Slide 1 — Problem and outcome

Infrastructure-as-code changes can accidentally expose storage or management ports. This local auditor checks Terraform and CloudFormation before deployment and gives the reviewer a prioritized risk view.

**Chosen challenge:** Project 2, Enterprise Security Guardrail Auditor.

### Slide 2 — Focused architecture

- Python JSON API accepts IaC source and returns a scan assessment.
- Python HCL/YAML parsers extract selected AWS resources.
- A versioned AWS baseline supplies rule identity, rationale, severity, and remediation.
- SQLite stores scans, findings, and human review decisions.
- Dashboard displays findings, severity, score, and score history.

### Slide 3 — Scan and risk flow

`IaC input → parse resources → evaluate selected rules → normalize findings → calculate weighted score → persist to SQLite → show dashboard`

The demo score assigns 25/16/9/4/1 points to Critical/High/Medium/Low/Informational findings and caps the index at 100. The score is deterministic and is not a probability of breach.

### Slide 4 — AI advice and human review

- LangChain retrieves approved rule, control, and mapping context with BM25.
- Finding content is bounded and common secrets are redacted before model context is built.
- The response returns source references and unavailable-context notices.
- A reviewer approves or rejects a suggestion with a reason.
- Neither AI nor the review action changes the deterministic scan result or applies infrastructure changes.

### Slide 5 — Demo boundaries and next validation

- The MVP covers literal public S3 access and internet-open SSH/RDP patterns in Terraform and CloudFormation.
- Dynamic Terraform values and CloudFormation intrinsic functions remain indeterminate.
- The API, assistant, local model/provider configuration, persistence, and UI need a local end-to-end validation pass.
- No cloud account or resource is used by this demo.
