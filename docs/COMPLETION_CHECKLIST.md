# Interview submission checklist

## Verified locally

- [x] Python API and LangChain assistant packages are declared for Python 3.11+ and install into one virtual environment.
- [x] Focused scanner/API/storage suite: 10 tests pass, covering risky and clean Terraform/CloudFormation, malformed and dynamic inputs, incomplete unsupported resources, bounded scores, history/reviews after restart, and graceful assistant failure.
- [x] RDP scanner spot check passes for Terraform and CloudFormation as `AWS-EC2-002` Critical.
- [x] Dashboard can load a saved scan from history and show its findings; the View action scrolls toward the findings section.
- [x] No cloud resources or cloud operations were used for this implementation or its checks.

## Still to validate or prepare

- [ ] Configure a working OpenAI or Ollama provider and verify live AI advice, source citations, secret-like evidence redaction, and unavailable-context notices end to end. Mocked provider failure is covered; live provider behavior remains unverified.
- [ ] Add the Phase 1 Tagle summary (placeholder; supply the completed summary before submission).
- [x] Keep [`prompts.md`](../prompts.md) focused on prompts that directed implementation, validation, and documentation.
- [ ] Keep [`solution-presentation.md`](../solution-presentation.md) aligned with verified behavior and the live-AI limitation.
- [ ] Review all tracked, modified, deleted, and untracked files for intended public contents and secrets; decide whether to include `Sample/` and generated Angular output.
- [ ] Create the public GitHub repository and add/push a remote only after approving its contents. No remote is currently configured and nothing has been pushed.

## Remaining limits

The API is unauthenticated and intended for localhost. The scanner covers only selected AWS S3 public-access/encryption and security-group SSH/RDP patterns; unresolved values and unsupported resources are incomplete. SQLite is local demo storage. AI is advisory and never applies IaC.
