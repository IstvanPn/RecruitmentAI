# Technical Architecture — Initial Mapping

## Logical layers
- Owner and governance layer.
- AI Management Assistant control plane.
- Chief-led operational company.
- Separate recruitment discovery workflows.
- Separate Venture Lab workstream.

## Planned implementation mapping
- `config/`: declarative company, agent, department, guardrail, recruitment and scheduling configuration.
- `agents/`: agent definitions and orchestration.
- `app/`: dashboard, management UI, approval flows and recruitment workspaces.
- `database/`: persistent records, outcomes, audit events and configuration versions.
- `docs/`: authoritative operating and technical documentation.

## Important boundary
The architecture register confirms the organisational model. It does not define all technical details such as per-agent permissions, model selection, API budgets, audit retention or scheduler timings. Those remain implementation decisions and must not be silently assumed.
