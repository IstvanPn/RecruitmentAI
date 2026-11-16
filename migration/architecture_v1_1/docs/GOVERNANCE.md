# Governance and Guardrails

## Confirmed rules
- Company Owner retains ultimate authority.
- AI Management Assistant is a separate owner-facing control plane.
- Management Assistant cannot change its own permissions.
- Management Assistant cannot rewrite its own protected guardrails.
- Management Assistant cannot independently publish owner-controlled changes.
- Management Assistant cannot change API credentials or spending limits.
- Management Assistant cannot make recruitment decisions on behalf of Chief.
- External application submission requires individual owner approval for each application.
- An APPLY decision is not permission to submit an application.

## Unresolved governance decisions
The authoritative register identifies the following as outstanding:
- Per-agent read/write permissions.
- API budget and token limits.
- Security implementation details.
- Audit and retention rules.
- Emergency shutdown and recovery procedure.

## Enforcement
Configuration files describe policy; application code must enforce it. Do not enable live external actions until the permission checks, audit trail and approval workflow have been implemented and tested.
