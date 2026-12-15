---
name: discover-and-disclose-a-random-site-finding
description: Find fresh bug bounty targets yourself by rotating niche and region across custom-built ecommerce and SaaS sites, checking for a formal programme or disclosure route first, running passive-only recon, ranking leads by evidence, and disclosing confirmed findings directly when no programme exists. Use when the user wants to find fresh sites to hunt for bug bounty or responsible disclosure instead of waiting for an assigned programme target.
license: MIT
metadata:
  domain: security
  tags: bug-bounty, target-discovery, responsible-disclosure, passive-recon
  triggers: find fresh sites for bug bounty; random site bounty hunting; discover new disclosure targets
---

# Find fresh bug bounty targets yourself by rotating niche and region across custom-built ecommerce and SaaS sites, checking for a formal programme or disclosure route first, running passive-only recon, ranking leads by evidence, and disclosing confirmed findings directly when no programme exists

## Purpose

Find fresh bug bounty targets yourself by rotating niche and region across custom-built ecommerce and SaaS sites, checking for a formal programme or disclosure route first, running passive-only recon, ranking leads by evidence, and disclosing confirmed findings directly when no programme exists.

## When to use

Use when the user wants to find fresh sites to hunt for bug bounty or responsible disclosure instead of waiting for an assigned programme target.

## When NOT to use

Do not use this for general availability tuning; use observability instead.

## Inputs required

- The system, asset or data in scope
- The threat model and the attacker capability
- The compliance or audit obligation

## Procedure

1. Rotate niche and region every batch and prefer custom-built ecommerce and small-to-mid SaaS over hosted storefronts, skipping government sites, tiny hobby shops and every domain already in the checked-sites registry — a site is checked once, never rechecked, and each domain is recorded with date and outcome.
2. Check for a formal route before any recon beyond the homepage: the security.txt file, a responsible-disclosure page, or a bug bounty programme listing. If a programme exists it is the only route — read its scope and hunt inside it; never report around a programme that exists.
3. When no programme exists, find the real disclosure contact on the site's own domain (security or support address, contact page) and verify it belongs to that domain; never guess an address.
4. Keep recon passive until permission exists: public pages, product pages, add-to-cart forms and public scripts only, quoting exact field names and values from public markup — a client-supplied price field, or a product-id field paired with a price, is the classic custom-store logic lead — plus cookie flags and signing or upload endpoints named in public scripts.
5. Hold the guardrails on any site with no programme: no live probing or tampering, no fuzzing, no uploads, no account creation or login attempts, no other users' data or orders, no completed orders, payments, data changes or financial loss; a passive lead stays labelled a lead until verified with permission or in a local lab.
6. Rank every lead HIGH, MEDIUM or LOW by signal strength and record the exact page URL, quoted field names and values, programme status, disclosure contact and date — no evidence fields, no lead.
7. Dedupe the mechanism before investing further, verify only inside programme scope, with written permission or in a local lab, and send a confirmed finding direct: the bug, proof with real values, demonstrated impact, a concrete fix, an honest line about what was not done, and a polite credit or reward ask as the closing line only, with no amount demanded.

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
- `triage-a-bug-bounty-finding`
- `triage-a-security-finding`
