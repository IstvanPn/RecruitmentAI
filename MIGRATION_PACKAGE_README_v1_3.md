# Recruitment AI Migration Package v1.3

**Updated:** 17 November 2026  
**Architecture source:** Owner-approved Architecture Register v1.1 (16 November 2026)  
**Latest agent source incorporated:** Agent 6 — Outcomes Analyst (17 November 2026)

This package updates the existing v1.2 migration package. It preserves the approved architecture and incorporates the latest Agent 6 specification as the current Agent 6 instruction source. No historical prompt comparison or recovery step is required before using this latest specification.

## Contents
- `config/` — YAML configuration records.
- `docs/AUTHORITATIVE_ARCHITECTURE_REGISTER.md` — governing architecture baseline.
- `docs/AGENT_6_OUTCOMES_ANALYST.md` — complete current Agent 6 specification, sections A–P.
- `docs/AGENT_SPECIFICATIONS.md` — six-agent mandate register.
- `docs/CROSS_AGENT_COLLABORATION.md` — cross-agent operating framework.
- `docs/SHARED_INTELLIGENCE_AND_MEMORY.md` — shared information and memory dependencies.
- `docs/UNRESOLVED_REQUIREMENTS.md` — technical/operational implementation backlog.
- `docs/SUPERSEDED_INSTRUCTIONS.md` — superseded interpretations and latest approved alternatives.
- Supporting architecture, governance, operating model, status and changelog documents.

## Important boundary
These files describe the Company's application architecture and business instructions for an application that will connect to OpenAI through the API. They do not copy OpenAI internal platform guardrails or hidden ChatGPT instructions. OpenAI platform policies apply independently.

## Remaining work
The Agent 6 business specification is incorporated. Technical implementation remains: schemas, read/write permissions, integrations, API/model configuration, security, audit/retention, tests and independently approved Python schedules. Detailed current instructions for Agents 1–5 are not included in this update. Do not invent missing details.
