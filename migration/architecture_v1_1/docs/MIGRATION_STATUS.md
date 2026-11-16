# Migration Status

## Source document
AI Recruitment Company — Authoritative Architecture Register, Version 1.1, 16 November 2026.

## Confirmed
- Three architectural layers.
- Six core recruitment agents and their primary responsibilities.
- Standard Job Hunt and Direct-to-Company Opportunity Intelligence are separate departments/workflows.
- Those workflows feed a shared opportunity pool and then the Opportunity Analyst, Recruiter Analyst and Chief.
- Direct-to-Company retains independent discovery rules and a separate daily report section.
- AI Management Assistant is a separate owner-facing control plane.
- Individual owner approval is required for every external application submission.
- Python schedules must be defined independently of ChatGPT schedules.
- Venture Lab is a separate workstream; Venture Operations is conditional.

## Still outstanding in the source register
- Exact agent identifiers.
- Per-agent read/write permissions.
- API budget and token limits.
- Security implementation details.
- Audit and retention rules.
- Emergency shutdown and recovery procedure.
- Venture Operations traction threshold.
- New scheduler frequencies and times.

## Additional migration work still required
- Recover complete original instructions for each core agent.
- Recover complete detailed recruitment rules and scoring rubric.
- Recover exact reporting templates and schedules.
- Confirm detailed departmental responsibilities and discovery guardrails.
- Confirm candidate data handling, retention and deletion requirements.
- Confirm exact application approval UX and audit evidence requirements.

## Status
Architecture baseline documented. Not production-ready. Do not activate autonomous operations or external submission.
