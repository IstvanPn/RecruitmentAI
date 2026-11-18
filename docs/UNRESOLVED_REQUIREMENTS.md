# Unresolved Technical and Operational Requirements Register

This is a consolidated implementation backlog, not a set of approved settings.

## 1. Original source material
Current detailed instruction sources for Chief, Opportunity Analyst, Recruiter Analyst, Application Agent and Interview Coach; supporting documents; templates/examples; task/report formats. The latest Agent 6 specification supplied on 17 November 2026 is incorporated as its current source and does not require historical comparison or recovery.

## 2. Scoring and assessment
Opportunity fit formula; requirement weighting; essential/desirable weighting; technical, industry and seniority scoring; salary-likelihood method; interview-probability method; recruiter-screening score; interview-readiness score; confidence/uncertainty representation; whether calculations occur in agents or application code. Chief decision thresholds of 75%/80% are confirmed; underlying mathematics are not.

## 3. Agent communication and orchestration
Exact task/response schemas; direct agent messaging versus Chief-mediated routing; analyst-to-analyst requests; assignment and completion tracking; failure/timeouts; duplicate-task detection; conflict storage; retries and recovery.

## 4. Data and memory
Candidate Master Profile, Knowledge Base, Opportunity Pool, assessments, application/interview/outcome records and decision-log schemas; read/write permissions; retention/deletion/correction; provenance; backup and recovery.

## 5. Application Agent
Original CV template; naming/versioning; Word/PDF generation; package storage; approval record and interface; browser/email submission permissions; handling package changes after approval; confirmation evidence for APPLIED.

## 6. Interview Coach
Exact activation evidence; original preparation template; question-generation method; mock interview procedure; answer rubric; readiness score; cheat-sheet template; post-interview questionnaire; recording/transcript permissions and retention; calendar/meeting integrations.

## 7. Outcomes Analyst
Final status taxonomy and definitions; evidence per status; application/interview conversion formulas; response-time calculation; rejection taxonomy; weekly metrics and reporting periods; Gmail permissions; automated inbox monitoring; handling missing/conflicting status information.

## 8. External integrations
Web research; employer career pages and ATS; salary sources; document generation; storage; Gmail; application portals; calendar; pipeline; shared database; reporting/export. Prior use of a tool does not automatically authorise the standalone application to use it.

## 9. OpenAI API and model configuration
Model per agent; reasoning configuration; context-window requirements; token limits and budgets; tool-calling permissions; structured outputs; prompt versioning/caching; context compaction; session persistence; retry/rate limits; error handling; evaluation/testing; fallback behaviour. No model assignments are approved.

## 10. Security and governance
Per-agent permissions; API-key and credential storage; encryption; data residency; API data retention/consent; audit schema and retention; immutable decision history; approval request format; emergency disable; recovery; rollback; test environment permissions.

## 11. Python schedules
Fresh Owner approval required for Standard Job Hunt, Direct-to-Company Intelligence, assessment processing, application follow-ups, interview triggers, outcomes processing and weekly reports; timezone handling; retry/missed-run behaviour. No Python schedule times or frequencies are approved.

## 12. Outcomes-specific remaining questions
Current Agent 6 specification is incorporated; exact status taxonomy; KPI definitions/formulas; reporting templates; review frequency; outcome retention; Gmail permissions; automated monitoring permission; evidence requirements; database read/write; audit requirements; model configuration; persistent memory design.
