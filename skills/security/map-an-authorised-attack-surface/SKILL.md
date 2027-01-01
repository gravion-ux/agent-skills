---
name: map-an-authorised-attack-surface
description: Map the attack surface of an authorised target before testing: assets, roles, entry points and data flows, ranked by demonstrated-impact potential. Use when the user has written authorisation or a programme scope and wants a ranked testing map before sending a single probe.
license: MIT
metadata:
  domain: security
  tags: attack-surface, recon, scope, test-plan
  triggers: map an authorised attack surface; plan a security test scope; rank entry points before testing
---

# Map the attack surface of an authorised target before testing: assets, roles, entry points and data flows, ranked by demonstrated-impact potential

## Purpose

Map the attack surface of an authorised target before testing: assets, roles, entry points and data flows, ranked by demonstrated-impact potential.

## When to use

Use when the user has written authorisation or a programme scope and wants a ranked testing map before sending a single probe.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Record the authorisation boundary first: in-scope assets, eligible roles, excluded classes and every testing restriction.
2. Inventory entry points from public sources and the application's own interface: routes, forms, uploads, APIs and third-party integrations.
3. List every user role and what each role can legitimately reach, because authorisation flaws live in the gaps between roles.
4. Trace the money and data flows: payments, credits, exports, password resets and anything that changes another user's state.
5. Rank the surface by impact potential: access control and authentication first, then business logic, injection and file handling.
6. Note the negative space too: features that exist in the interface but are missing from the scope, which stay untouched.
7. Turn the map into a test plan with one hypothesis per entry point and the evidence each test must capture.

## Output contract

A finding with evidence, impact, a concrete fix and a verification step.

## Validation checklist

- [ ] The finding is reproducible
- [ ] The fix closes the path rather than hiding the symptom
- [ ] No secret appears in the output or the diff

## Safety notes

Never test against a system without written authorisation, and never print credentials while investigating.

## Related skills

- `add-input-validation-to-an-endpoint`
- `enforce-authorisation-on-an-api`
- `enforce-mfa-for-an-organisation`
