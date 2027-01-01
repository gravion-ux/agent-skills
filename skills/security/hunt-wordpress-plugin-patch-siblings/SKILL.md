---
name: hunt-wordpress-plugin-patch-siblings
description: Diff a WordPress plugin security release against its previous version, identify exactly what was fixed, and hunt incomplete fixes and sibling bugs at every adjacent call site. Use when the user wants to audit a WordPress plugin right after a security fix ships, looking for the sibling issue the patch missed.
license: MIT
metadata:
  domain: security
  tags: wordpress, patch-diff, sibling-bug, plugin-security
  triggers: hunt wordpress patch siblings; diff a plugin security fix; incomplete wordpress plugin fix
---

# Diff a WordPress plugin security release against its previous version, identify exactly what was fixed, and hunt incomplete fixes and sibling bugs at every adjacent call site

## Purpose

Diff a WordPress plugin security release against its previous version, identify exactly what was fixed, and hunt incomplete fixes and sibling bugs at every adjacent call site.

## When to use

Use when the user wants to audit a WordPress plugin right after a security fix ships, looking for the sibling issue the patch missed.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Download the fixed release and the immediately previous version from the official plugin directory and diff them security-first.
2. Name precisely what the patch changed: the capability check, nonce, sanitisation or escaping that was added, and the credited report it answers.
3. Search the whole plugin for every other call site of the same pattern: same AJAX action family, same REST route shape, same unsanitised parameter.
4. Check whether the fix is complete: a nonce without a capability check, or escaping in one output context but not another, is an incomplete fix.
5. Dedupe each candidate against the plugin's public vulnerability record and changelog credits before investing in proof.
6. Prove any candidate only in a local WordPress lab with the lowest-privilege role that reaches it, capturing request, response and a negative control.
7. Report only lab-proven, deduped findings with affected versions, the patch-diff evidence and a concrete remediation.

## Output contract

A finding with evidence, impact, a concrete fix and a verification step.

## Validation checklist

- [ ] The finding is reproducible
- [ ] The fix closes the path rather than hiding the symptom
- [ ] No secret appears in the output or the diff

## Safety notes

Never test against a system without written authorisation, and never print credentials while investigating.

## Related skills

- `hunt-verify-and-report-a-bug-bounty-finding`
- `patch-a-critical-cve`
- `add-input-validation-to-an-endpoint`
