# Authoritative Architecture Register — v1.1

**Owner decisions confirmed:** 16 November 2026  
**Status:** Authoritative architecture baseline, incorporated into migration package v1.3.

## 1. Organisational architecture

Three layers are confirmed:
1. **Owner and governance layer:** Company Owner — ultimate authority, approvals, security and governance.
2. **Management control plane:** AI Management Assistant — separate owner-facing management system, not part of the operational recruitment hierarchy.
3. **Operational company:** Chief-led recruitment operations, six core agents, separate departments/workflows and Venture Lab.

The AI Management Assistant supports agent configuration, proposed changes, testing, governance administration and approval workflows. It cannot change its own permissions, rewrite protected guardrails, independently publish Owner-controlled changes, change API credentials or spending limits, or make recruitment decisions for Chief.

## 2. Six core recruitment agents

| # | Agent | Primary responsibility |
|---|---|---|
| 1 | Chief Agent | Strategy, coordination and final recruitment decisions |
| 2 | Opportunity Analyst | Role suitability, salary, fit and eligibility analysis |
| 3 | Recruiter Analyst | Recruiter perspective, positioning and interview likelihood |
| 4 | Application Agent | Tailored CVs, cover letters and application answers |
| 5 | Interview Coach | Interview preparation after an interview is secured |
| 6 | Outcomes Analyst | Application tracking, outcomes and continuous improvement |

Aliases: Application Agent = Application & CV Department; Interview Coach = Interview Readiness Department; Outcomes Analyst = Outcomes & Recruitment Intelligence. Aliases do not create additional agents.

## 3. Separate scouting workflows

Standard Job Hunt and Direct-to-Company Opportunity Intelligence are departments/workflows, not additional core agents. They may contain specialists without automatically making those specialists part of the six-agent core. Both feed the shared opportunity pool, then Opportunity Analyst and Recruiter Analyst, followed by Chief's decision.

## 4. Individual external application approval

The Application Agent may prepare applications after Chief approves APPLY. Every external submission requires individual Owner approval for that specific application. APPLY is preparation authority, not submission permission. No blanket approval is permitted.

## 5. Scheduling

Python does not automatically inherit ChatGPT automation schedules. New Python schedules must be defined and approved independently. Historical schedules are references only; no new times or frequencies are approved.

## 6. Separate workstreams

Career & Income contains Standard Job Hunt and Direct-to-Company Opportunity Intelligence. Venture Lab remains a separate business workstream with Venture Lab Discovery and conditional Venture Operations.

## 7. Outstanding architecture decisions

Exact agent identifiers; per-agent read/write permissions; API budgets and token limits; security implementation; audit and retention; emergency shutdown and recovery; Venture Operations traction threshold; and scheduler frequencies/times remain unresolved.

This register is reproduced as the architecture source for this package. It does not supersede the more detailed current Agent 6 specification supplied on 17 November 2026.
