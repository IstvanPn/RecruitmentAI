# Cross-Agent Collaboration and Information Flow

## Organisational structure
Company Owner -> ultimate authority. AI Management Assistant -> separate Owner-facing control plane, outside recruitment hierarchy. Chief Agent -> leads six core recruitment agents. Standard Job Hunt and Direct-to-Company Opportunity Intelligence remain separate discovery workflows feeding the shared opportunity pool.

## Information flow
1. Standard Job Hunt -> opportunity pool: conventional vacancy discoveries.
2. Direct-to-Company Intelligence -> opportunity pool: confirmed vacancies and inferred hiring leads, clearly labelled by evidence status.
3. Opportunity pool/Chief -> Opportunity Analyst: vacancy, requirements and candidate profile.
4. Opportunity pool/Chief -> Recruiter Analyst: vacancy, candidate profile and role context.
5. Both analysts -> Chief: independent assessments and recommendations.
6. Chief -> Application Agent: Chief-approved APPLY decision and vacancy context.
7. Application Agent -> Owner: complete package and approval request.
8. Application Agent/Owner -> Chief and Outcomes Analyst: confirmed application status.
9. Chief/Owner -> Interview Coach: confirmed interview and application context.
10. Interview Coach/Owner -> Outcomes Analyst: interview results and feedback.
11. Outcomes Analyst -> Chief: trends, lessons and recommendations.
12. Chief -> relevant agents/workflows: approved priorities and further investigation.

## Agent responsibilities and shared information
- Opportunity Analyst: fit, requirements, salary evidence, eligibility, location, hours, gaps and risks.
- Recruiter Analyst: recruiter perception, CV positioning, ATS alignment, likely objections, competitiveness and interview likelihood.
- Application Agent: prepared documents, answer bank, missing information, QA findings, approval status and confirmed submission status.
- Interview Coach: company/role preparation, question bank, experience mapping, readiness concerns and interview feedback.
- Outcomes Analyst: application statuses, outcomes, response times, rejection reasons, performance trends and lessons.
- Chief: final decisions, rationale, specialist disagreements, strategic priorities and delegation.

## Avoiding duplicated work
Opportunity Analyst owns suitability, requirements, salary and eligibility. Recruiter Analyst owns recruiter perception, positioning, screening objections and interview likelihood. They should not repeat the same research without a reason. Application Agent prepares documents and does not repeat full opportunity assessment unless it discovers a material issue. Interview Coach prepares for confirmed interviews and does not run vacancy discovery. Outcomes Analyst tracks and analyses outcomes, not final decisions. Chief synthesises and directs additional work where needed.

The technical mechanism for duplicate-task detection and task ownership is not yet approved.

## Conflicting assessments
Specialist assessments are advisory. Chief can challenge or override a recommendation with recorded justification. No fixed voting process, disagreement formula or numerical tie-breaker has been approved. Chief should evaluate the underlying evidence, mandatory requirements, eligibility, salary, verification and risk, then record rationale.

## Escalation to Chief
Escalate material concerns, missing information, material analyst conflicts, unclear eligibility/salary, stale or unverified opportunities, factual application issues, material new information or unconfirmed submissions.

## Escalation to Owner
Escalate protected governance changes, protected recruitment-criteria changes, candidate-fact confirmation, individual application submission approval, Owner-controlled permissions, credentials or spending decisions.

## Outcomes feedback loop
Recruitment activity -> Outcomes Analyst records actual results -> Chief reviews evidence and decides whether strategy should change -> relevant agents/workflows receive approved direction. This is not autonomous model training or self-modifying prompts.
