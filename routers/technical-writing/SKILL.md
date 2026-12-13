---
name: router-technical-writing
description: Route work in the Technical writing domain to the right leaf skill. Use when a task clearly belongs to technical-writing.
license: MIT
metadata:
  domain: technical-writing
  tags: router, routing, technical-writing
  triggers: route a technical-writing task; which technical-writing skill should I use
---

# Technical writing router

## Purpose

List every leaf skill in the technical-writing domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside technical-writing and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for a reference-manual API listing; use api-design instead.

## Inputs required

- The technical subject and the reader's level
- The decision the reader must make
- The evidence and examples available

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A precise technical document with a clear structure, correct terminology and verified examples.

## Validation checklist

- [ ] The terminology is consistent throughout
- [ ] Every instruction was followed once end to end
- [ ] The document states its assumptions

## Safety notes

Never state a performance, security or compatibility claim that was not verified.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `convert-a-meeting-recording-into-a-document` | Use when the user has a recording or transcript and wants a usable written record. |
| `edit-a-document-for-clarity` | Use when the user has a draft that is correct but hard to follow. |
| `explain-a-technical-concept-to-a-senior-reader` | Use when the user needs to explain a technical subject to someone who will decide about it. |
| `explain-a-tradeoff-with-numbers` | Use when the user needs to justify a technical trade-off with measurements rather than opinion. |
| `review-a-technical-document-for-accuracy` | Use when the user wants a technical document checked before it is published or circulated. |
| `structure-a-long-document` | Use when the user has a lot of material and needs it organised into a usable document. |
| `write-a-benchmark-report` | Use when the user has performance measurements and wants to publish them. |
| `write-a-comparison-of-two-approaches` | Use when the user needs to choose between two technical options and wants the comparison written down. |
| `write-a-migration-plan-for-users` | Use when the user is changing something that existing users will have to deal with. |
| `write-a-postmortem` | Use when the user wants to document an incident so the same failure is less likely to repeat. |
| `write-a-runbook-for-an-operational-task` | Use when the user wants a runbook for a recurring or risky operational task. |
| `write-a-technical-abstract` | Use when the user needs a short summary of a technical piece of work. |
| `write-a-technical-postmortem-timeline` | Use when the user needs the chronological record for an incident review. |
| `write-a-technical-proposal` | Use when the user wants to propose a technical course of action for approval. |
| `write-a-technical-slide-deck` | Use when the user needs to present technical material as slides. |
| `write-a-technical-tutorial-for-developers` | Use when the user wants to teach a developer how to do something with the product or the library. |
| `write-a-threat-model-document` | Use when the user wants to document the security risks of a system or a design. |
| `write-an-api-design-document` | Use when the user needs to document the design of an interface before it is built. |
| `write-an-architecture-decision-record-for-a-reviewer` | Use when the user wants to record a significant technical decision. |
| `write-an-engineering-design-doc` | Use when the user needs to document how a system or feature should be built. |
| `write-an-rfc-for-review` | Use when the user wants to propose a change for structured team review. |
| `write-code-examples-that-actually-run` | Use when the user wants examples in a document that will not be wrong when copied. |
