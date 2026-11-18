# Technical Architecture Baseline — Migration Package v1.3

## Governing source

The organisational structure and Owner decisions are governed by the **Authoritative Architecture Register v1.1 dated 16 November 2026**. The current Agent 6 instruction source is the Owner-supplied **Agent 6 — Outcomes Analyst** specification dated 17 November 2026, incorporated in full in `AGENT_6_OUTCOMES_ANALYST.md`.

## Layers
- Company Owner: ultimate authority, governance and approvals.
- AI Management Assistant: separate Owner-facing control plane; not a seventh recruitment agent and not subordinate to Chief.
- Chief Agent: executive authority for the operational recruitment layer.
- Six core recruitment agents: Chief, Opportunity Analyst, Recruiter Analyst, Application Agent, Interview Coach and Outcomes Analyst.
- Separate discovery workflows: Standard Job Hunt and Direct-to-Company Opportunity Intelligence feed the shared opportunity pool; they are not core recruitment agents.
- Venture Lab remains a separate business workstream.

## Recruitment flow
Discovery workflows -> shared opportunity pool -> Opportunity Analyst and Recruiter Analyst -> Chief decision -> Application Agent -> individual Owner approval -> external submission -> Interview Coach when interview is confirmed -> Outcomes Analyst -> Chief learning loop.

## OpenAI API implementation boundary
This package documents the Company's application architecture, business instructions, approved governance and outstanding implementation requirements. It does not attempt to copy OpenAI's internal platform safety policies or hidden ChatGPT instructions into the application. The application connects to OpenAI through the API and implements its own Owner-approved agent instructions, tool permissions, data model, orchestration and business controls. OpenAI platform policies apply independently.

## Configuration approach
YAML files in `config/` record the current architecture and business configuration. They are not production-ready agent prompts. Agent-specific instructions should be represented as application-owned prompt/configuration assets and connected to OpenAI API calls at runtime. Do not treat unresolved integration permissions or technical details as approved.

## Scheduling
Python must not automatically inherit ChatGPT automation schedules. New Python schedules require independent Owner approval. No schedule times or frequencies are approved.

## Implementation caution
This is an architecture and instruction package, not a production deployment. Validate business logic, permissions, security, data handling, API configuration, integrations and tests before activation.
