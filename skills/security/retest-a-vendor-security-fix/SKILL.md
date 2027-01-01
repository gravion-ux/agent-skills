---
name: retest-a-vendor-security-fix
description: Retest a vendor's fixed build against the original proof of concept, with negative controls, and give an honest fixed, partial or still-vulnerable verdict. Use when the user has a fixed build or patched version from a vendor and must confirm whether the reported vulnerability is actually closed.
license: MIT
metadata:
  domain: security
  tags: retest, vendor-fix, regression, verification
  triggers: retest a vendor fix; verify a patched build; is this vulnerability fixed now
---

# Retest a vendor's fixed build against the original proof of concept, with negative controls, and give an honest fixed, partial or still-vulnerable verdict

## Purpose

Retest a vendor's fixed build against the original proof of concept, with negative controls, and give an honest fixed, partial or still-vulnerable verdict.

## When to use

Use when the user has a fixed build or patched version from a vendor and must confirm whether the reported vulnerability is actually closed.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Rebuild the exact original test setup in a local lab: same roles, same seeded data, same request sequence that proved the finding.
2. Install the fixed build in the lab and record its exact version and checksum before sending any test request.
3. Replay the original proof of concept unchanged and capture the full request and response as evidence.
4. Run the negative controls: the same request without the flaw's precondition, and the legitimate request that must still succeed for authorised users.
5. Probe the neighbouring paths the fix might have missed: sibling endpoints, other roles and the same parameter in bulk or nested forms.
6. Classify the result honestly as fixed, partially fixed or still vulnerable, naming the exact request that decided it.
7. Report the verdict with paired before-and-after evidence and thank the vendor, asking for credit confirmation in the same message.

## Output contract

A finding with evidence, impact, a concrete fix and a verification step.

## Validation checklist

- [ ] The finding is reproducible
- [ ] The fix closes the path rather than hiding the symptom
- [ ] No secret appears in the output or the diff

## Safety notes

Never test against a system without written authorisation, and never print credentials while investigating.

## Related skills

- `add-security-headers-to-a-web-app`
- `build-a-security-research-evidence-log`
- `prepare-for-a-security-questionnaire`
