---
name: router-legal-compliance
description: Route work in the Legal and compliance domain to the right leaf skill. Use when a task clearly belongs to legal-compliance.
license: MIT
metadata:
  domain: legal-compliance
  tags: router, routing, legal-compliance
  triggers: route a legal-compliance task; which legal-compliance skill should I use
---

# Legal and compliance router

## Purpose

List every leaf skill in the legal-compliance domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside legal-compliance and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for a routine internal policy note; use documentation instead.

## Inputs required

- The document, process or data in scope
- The jurisdiction and the obligations
- The deadline and the risk of non-compliance

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A review with the obligations mapped, the gaps listed and a recommendation per gap.

## Validation checklist

- [ ] Every requirement is traced to a source clause
- [ ] Gaps are ranked by severity
- [ ] The output states that it is not legal advice

## Safety notes

Never present the output as legal advice, and never sign, file or publish on the user's behalf.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `build-a-compliance-checklist` | Use when the user wants a checklist that makes an ongoing compliance obligation manageable. |
| `check-a-licence-compatibility` | Use when the user wants to know whether two licences or components can legally be combined. |
| `document-a-compliance-evidence-trail` | Use when the user wants to be able to show that a control is actually operating. |
| `flag-unusual-terms-in-a-supplier-agreement` | Use when the user wants to know which terms in a supplier agreement depart from normal. |
| `handle-a-subject-access-request` | Use when the user has received a request from a person asking for their personal data. |
| `keep-a-licence-and-notice-register` | Use when the user wants a maintained list of the licences and notices that apply to the organisation. |
| `map-privacy-obligations-to-controls` | Use when the user wants to connect a privacy obligation to the technical or organisational control in place. |
| `plan-a-record-retention-schedule` | Use when the user wants a retention policy for the records the business creates. |
| `prepare-a-data-processing-agreement` | Use when the user needs a data processing agreement for a vendor that handles personal data. |
| `prepare-a-nda` | Use when the user needs a non-disclosure agreement for a conversation or a potential deal. |
| `prepare-a-training-attestation-list` | Use when the user needs to run a compliance training and track the acknowledgements. |
| `prepare-for-a-regulatory-inspection` | Use when the user has been told an inspection, audit or visit is coming. |
| `research-a-regulation-that-applies` | Use when the user needs to know whether a regulation applies to them and what it requires. |
| `review-a-contract-for-key-terms` | Use when the user wants the important clauses of a contract identified before they sign it. |
| `review-a-marketing-claim-for-compliance` | Use when the user wants to check that a marketing or advertising claim will stand up to scrutiny. |
| `run-a-vendor-risk-assessment` | Use when the user is assessing a new or existing supplier before relying on it. |
| `triage-a-legal-question-without-counsel` | Use when the user has a legal question and needs to know how to act before counsel is available. |
| `write-a-policy-and-get-it-approved` | Use when the user wants to draft an internal policy and have it adopted. |
