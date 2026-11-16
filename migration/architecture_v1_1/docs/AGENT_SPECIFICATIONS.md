# Agent Specifications — Architecture Baseline

This document records only the responsibilities explicitly stated in the authoritative architecture register. Detailed prompts, tool permissions, input/output schemas, activation logic and agent-specific restrictions still need to be migrated from the original agent instructions.

| Agent | Confirmed primary responsibility | Reports to |
|---|---|---|
| Chief Agent | Strategy, coordination and final recruitment decisions | Company Owner |
| Opportunity Analyst | Role suitability, salary, fit and eligibility analysis | Chief Agent |
| Recruiter Analyst | Recruiter perspective, positioning and interview likelihood | Chief Agent |
| Application Agent | Tailored CVs, cover letters and application answers | Chief Agent |
| Interview Coach | Interview preparation after an interview is secured | Chief Agent |
| Outcomes Analyst | Application tracking, outcomes and continuous improvement | Chief Agent |

## Aliases
- Application Agent = Application & CV Department.
- Interview Coach = Interview Readiness Department.
- Outcomes Analyst = Outcomes & Recruitment Intelligence.

These are aliases, not additional agents.

## Separate control plane
AI Management Assistant: owner-facing management system outside the recruitment operational hierarchy.
