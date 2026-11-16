# RecruitmentAI migration pack

Baseline: AI Recruitment Company — Authoritative Architecture Register, v1.1 (16 November 2026).

This is an additive starter pack. Copy the files into the existing `RecruitmentAI` project, preserving your current files until you have reviewed the changes.

## Important status labels
- `confirmed`: explicitly approved in the authoritative architecture register.
- `known_baseline_needs_validation`: carried forward from prior recruitment planning context; validate against the detailed original agent instructions before production.
- `pending_owner_decision`: deliberately left unset because the register says it is unresolved.
- `provisional`: a technical identifier or implementation choice, not an owner-approved business rule.

## Installation
1. Unzip this package.
2. Open the extracted `RecruitmentAI_migration_pack` folder.
3. Copy its `config/` and `docs/` folders into your existing `~/RecruitmentAI/` folder.
4. If macOS asks whether to replace files, choose **Keep Both** or cancel and ask before overwriting. In particular, do not overwrite your existing `company.yaml`, `agents.yaml`, or `guardrails.yaml` without reviewing them.
5. Review `docs/MIGRATION_STATUS.md` before activating any agents.

This pack does not connect to OpenAI, run agents, schedule jobs, submit applications, or implement security enforcement. It documents the approved architecture and marks outstanding implementation decisions.
