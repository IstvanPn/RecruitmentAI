# Shared Intelligence and Memory Framework

## Confirmed functional stores
- Candidate Master Profile.
- Shared Recruitment Knowledge Base.
- Opportunity Pool.
- Opportunity Assessments.
- Recruiter Assessments.
- Application Records.
- Interview Records.
- Outcomes Records.
- Strategic Intelligence/Decision Log.

These are functional information categories. Exact database tables, relationships and access-control rules are not approved.

## Candidate Master Profile
Authoritative candidate facts should include employment history, responsibilities, achievements, skills, technical knowledge, qualifications, certifications, training, career objectives, salary requirements, location and working-hour preferences, employment eligibility, relocation preferences and known experience gaps. Application Agent and Recruiter Analyst must not silently alter facts. Corrections/new facts should be traceable to Owner or an appropriate verified source.

## Strategic Intelligence/Decision Log
Chief-owned strategic interpretation and decision history should capture recruitment decisions, specialist recommendations, disagreements, overrides and rationale, strategy, lessons, market observations, target/deprioritised companies, recurring strengths/weaknesses, open questions and strategic changes. Exact schema remains unresolved.

## Functional information dependencies
| Agent | Required information |
|---|---|
| Chief | Candidate and recruitment context, strategic intelligence and decision history |
| Opportunity Analyst | Candidate facts and opportunity information needed for suitability |
| Recruiter Analyst | Candidate facts, CV information and relevant recruitment intelligence |
| Application Agent | Candidate facts, authoritative CV and approved application context |
| Interview Coach | Candidate experience, submitted application and relevant interview history |
| Outcomes Analyst | Pipeline, application history, interview outcomes and performance information |

This is not a confirmed database permission matrix. Exact read/write permissions remain unresolved.

## Learning and adaptation
1. Agents perform assigned functions.
2. Actual outcomes are recorded.
3. Outcomes Analyst identifies patterns.
4. Outcomes Analyst recommends improvements.
5. Chief evaluates evidence.
6. Chief decides whether strategy should change.
7. Approved changes are communicated to relevant agents.

No autonomous model training, automatic prompt rewriting or unrestricted self-modification is authorised by this design. Protected instructions and governance remain controlled.
