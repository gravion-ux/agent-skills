---
name: build-a-security-research-evidence-log
description: Keep a tamper-evident evidence log for security research: timestamped captures, request and response pairs, controls and verdicts that survive triage scrutiny. Use when the user wants research evidence organised so any finding can be replayed and defended months later.
license: MIT
metadata:
  domain: security
  tags: evidence, research-log, proof, documentation
  triggers: build an evidence log; organise proof of concept captures; security research record keeping
---

# Keep a tamper-evident evidence log for security research: timestamped captures, request and response pairs, controls and verdicts that survive triage scrutiny

## Purpose

Keep a tamper-evident evidence log for security research: timestamped captures, request and response pairs, controls and verdicts that survive triage scrutiny.

## When to use

Use when the user wants research evidence organised so any finding can be replayed and defended months later.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Capture evidence at the moment of the test: full request and response, timestamp, account role and the exact build or version tested.
2. Pair every positive result with its negative control, the request that must fail when the flaw's precondition is removed.
3. Store captures unedited, with hashes, and keep annotations in a separate note so the raw evidence is never altered.
4. Log what was deliberately not done alongside what was done, so the limits of the testing are provable, not remembered.
5. Index the log by finding, product and date, with the report or submission each capture supports.
6. Redact secrets and personal data from any copy that leaves the lab, keeping the sealed original for disputes.
7. Review the log before every submission and delete any claim the captures do not actually prove.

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
- `build-a-vulnerability-management-program`
- `prepare-for-a-security-questionnaire`
