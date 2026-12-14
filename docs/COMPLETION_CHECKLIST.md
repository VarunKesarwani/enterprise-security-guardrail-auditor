# Complete the challenge today

The selected challenge is Project 2: Enterprise Security Guardrail Auditor. The limited submission scope is Python API-first, Terraform/CloudFormation scanning for selected AWS risks, SQLite, and a risk-score dashboard. This list separates setup, validation, and submission packaging.

## 1. Make the local stack runnable — about 45–75 minutes

- Install `src/API/security_auditor_api` and `src/AI/security_assistant` into one Python 3.11+ virtual environment.
- Start the API on `127.0.0.1:5080` and assistant on `127.0.0.1:8091`.
- Configure either an OpenAI API key or a reachable Ollama model, plus the matching `AI_ASSISTANT_TOKEN` on both processes.
- Confirm `/health` and the dashboard root load.
- If Angular is a hard interview requirement, install npm packages and build it. Otherwise the included static preview is the fallback UI.

**Blocked until:** package network access and a model provider/key or local Ollama are available.

## 2. Validate the MVP — about 60–90 minutes

- Terraform risky fixture: public S3 ACL and internet-open SSH; confirm `AWS-S3-006` and `AWS-EC2-001` findings.
- CloudFormation risky fixture: equivalent public S3 and open SSH patterns.
- Clean Terraform and CloudFormation examples: no findings; a clean result must have no unresolved diagnostics.
- Malformed input and dynamic values/intrinsics: actionable error or incomplete/indeterminate status, never a false clean pass.
- Confirm the score changes with severity and remains in the 0–100 range.
- Restart the API and confirm SQLite scan history and approve/reject decisions persist.
- Request an AI explanation: confirm source citations, unavailable-context notices, safe handling of secret-like evidence, and graceful failure when the model is unavailable.
- Complete the scan → findings → AI advice → review-decision flow in the dashboard.

## 3. Package the submission — about 30–60 minutes

- Add the Phase 1 Tagle summary.
- Review [`prompts.md`](../prompts.md) for the current prompt audit.
- Review [`solution-presentation.md`](../solution-presentation.md) and tailor the walkthrough to the features actually validated.
- Publish this local repository to a public GitHub repository and add its URL to the submission.
- State that no cloud resources were provisioned in this demo; there are none to decommission.

## Current state

- The local repo and first commit exist.
- The source includes the API, scanner, SQLite store, dashboard preview, Angular source, AWS baseline, pinned CIS controls/mappings, LangChain assistant/MCP, and solution deck.
- Runtime dependencies/model configuration and all end-to-end validation remain outstanding. Do not describe the full demo as validated until Section 2 passes.

Estimated remaining hands-on time: roughly 2.5–4 hours if dependency installation and model access work. If either dependency is unavailable, use the static dashboard preview and report AI as unavailable rather than simulating a live model response.
