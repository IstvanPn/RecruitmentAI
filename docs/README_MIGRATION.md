# RecruitmentAI Migration Package v1.3

This package contains the Owner-approved Architecture Register v1.1 and the latest Agent 6 instruction specification supplied on 17 November 2026.

## Contents
- `config/` — YAML records for company architecture, six agents, workflows, recruitment rules, governance and scheduling.
- `docs/AUTHORITATIVE_ARCHITECTURE_REGISTER.md` — governing architecture register.
- `docs/AGENT_6_OUTCOMES_ANALYST.md` — current Agent 6 specification, including sections A–P.
- `docs/AGENT_SPECIFICATIONS.md` — six-agent mandate and instruction-source status.
- `docs/CROSS_AGENT_COLLABORATION.md` — information flow, duplication boundaries, conflicts and escalation.
- `docs/SHARED_INTELLIGENCE_AND_MEMORY.md` — shared data concepts and functional memory dependencies.
- `docs/UNRESOLVED_REQUIREMENTS.md` — implementation backlog.
- `docs/SUPERSEDED_INSTRUCTIONS.md` — superseded interpretations and approved alternatives.
- Additional architecture, governance, operating model, migration status and changelog documents.

## Source-of-truth approach
The Architecture Register v1.1 governs company structure and Owner decisions. The latest Owner-supplied Agent 6 specification dated 17 November 2026 is the current Agent 6 instruction source and has been incorporated directly. It is not being held for historical comparison or source recovery.

## OpenAI API boundary
The application is intended to connect to OpenAI through the API. These files define the Company's own agent instructions, workflows and governance; they do not attempt to copy OpenAI internal platform guardrails or hidden ChatGPT instructions. OpenAI platform policies apply independently.

## Not a production deployment
This package is an implementation-ready documentation baseline for Agent 6, not a deployed runtime. API orchestration, model assignments, database schemas, per-agent permissions, integrations, security, testing and schedules still require technical implementation and appropriate approval. The detailed current instruction sources for Agents 1–5 are not included in this update.

## Validation
YAML files are intended to be valid YAML. Validate them in the target project environment before loading them into the application.
