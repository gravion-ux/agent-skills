---
name: write-a-private-vendor-disclosure-report
description: Write a short private disclosure report to a vendor with no bounty programme: demonstrated impact first, proof, root cause, fix, and a clear credit request. Use when the user found a real vulnerability in a product with no security programme and wants to report it privately and directly to the vendor.
license: MIT
metadata:
  domain: security
  tags: disclosure, vendor-report, responsible-disclosure, credit
  triggers: report a bug to a vendor privately; write a vendor disclosure email; no bounty programme how to report
---

# Write a short private disclosure report to a vendor with no bounty programme: demonstrated impact first, proof, root cause, fix, and a clear credit request

## Purpose

Write a short private disclosure report to a vendor with no bounty programme: demonstrated impact first, proof, root cause, fix, and a clear credit request.

## When to use

Use when the user found a real vulnerability in a product with no security programme and wants to report it privately and directly to the vendor.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Verify the contact from the vendor's own live site or security page; never guess an address, and use their form when no verified address exists.
2. Open with the demonstrated impact in one sentence, naming the data or privilege actually reached, then the affected product and version.
3. Give reproduction steps a developer can follow from a clean install, with the exact requests and the evidence captured during testing.
4. State honestly what was not done: no other users' data accessed, no orders placed, no data changed or deleted.
5. Name the root cause and the concrete fix, including the check or control that closes the hole.
6. Close by asking for credit in the changelog or advisory and whether a bounty or reward is available, without naming an amount or applying pressure.
7. Send once, log the date and recipient, and follow up politely only after a reasonable silence.

## Output contract

A finding with evidence, impact, a concrete fix and a verification step.

## Validation checklist

- [ ] The finding is reproducible
- [ ] The fix closes the path rather than hiding the symptom
- [ ] No secret appears in the output or the diff

## Safety notes

Never test against a system without written authorisation, and never print credentials while investigating.

## Related skills

- `write-a-vulnerability-report`
- `dedupe-a-vulnerability-report`
- `hunt-verify-and-report-a-bug-bounty-finding`
