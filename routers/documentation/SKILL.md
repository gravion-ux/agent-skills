---
name: router-documentation
description: Route work in the Documentation domain to the right leaf skill. Use when a task clearly belongs to documentation.
license: MIT
metadata:
  domain: documentation
  tags: router, routing, documentation
  triggers: route a documentation task; which documentation skill should I use
---

# Documentation router

## Purpose

List every leaf skill in the documentation domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside documentation and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for a persuasive article or campaign copy; use content-creation instead.

## Inputs required

- The audience and what they must be able to do
- The subject and the source material
- The format and the maintenance owner

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A document that answers the reader's question, with structure, examples and an owner.

## Validation checklist

- [ ] The document answers its stated question
- [ ] Examples are runnable and current
- [ ] Every claim can be traced to a source

## Safety notes

Never document a command you have not run, and never leave an internal secret in an example.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `assemble-a-case-document-pack` | Use when the user must submit documents to an authority, employer or institution and the pack has to be exact and professional. |
| `capture-a-screen-recording-as-documentation` | Use when the user wants a screen recording to serve as usable product documentation. |
| `document-a-configuration-option` | Use when the user needs a configuration option documented for adoption and support. |
| `document-a-local-development-setup` | Use when the user wants a local development setup that another contributor can reproduce. |
| `document-a-third-party-integration` | Use when the user wants documentation for a product that connects to a third-party service. |
| `document-an-api-for-consumers` | Use when the user wants API documentation that lets a consumer integrate without reading the code. |
| `document-an-error-code-and-its-fix` | Use when the user needs an error code documented so customers can diagnose and fix it. |
| `keep-documentation-in-sync-with-code` | Use when the user wants an automated way to keep published documentation aligned with code. |
| `maintain-a-documentation-style-guide` | Use when the user wants to establish or update the shared writing rules for a documentation set. |
| `plan-a-documentation-architecture` | Use when the user wants a plan for organizing and maintaining a documentation set. |
| `review-documentation-for-accuracy` | Use when the user wants a focused accuracy review of an existing document. |
| `structure-a-document-for-scanning` | Use when the user wants an existing document restructured for faster scanning and comprehension. |
| `write-a-changelog` | Use when the user needs a changelog that tracks releases and explains what changed. |
| `write-a-checklist-in-a-runbook` | Use when the user wants a runbook checklist that an operator can follow during an incident or task. |
| `write-a-comparison-table-of-options` | Use when the user wants readers to compare product plans, tools, methods, or configuration choices. |
| `write-a-conceptual-explanation` | Use when the user needs a conceptual explanation of how a product or subsystem works. |
| `write-a-data-dictionary` | Use when the user wants a data dictionary that defines a dataset for readers and consumers. |
| `write-a-decision-record-for-a-team` | Use when the user wants a durable record of why a technical or product decision was made. |
| `write-a-faq` | Use when the user wants a FAQ that resolves common questions about a product or service. |
| `write-a-glossary` | Use when the user wants a glossary that standardizes vocabulary across product documentation. |
| `write-a-how-to-article` | Use when the user wants an article that helps a reader complete a specific product task. |
| `write-a-migration-guide` | Use when the user needs a migration guide for moving between product or dependency versions. |
| `write-a-quickstart-guide` | Use when the user wants a quickstart that reaches a useful result in minutes. |
| `write-a-readme-for-a-project` | Use when the user needs a project README that gives a new reader a clear path to first success. |
| `write-a-reference-page` | Use when the user needs a reference page for an interface, command, or service. |
| `write-a-release-note-for-users` | Use when the user wants release notes that tell customers what changed and what to do. |
| `write-a-troubleshooting-guide` | Use when the user wants a troubleshooting guide for recurring product or service failures. |
| `write-a-tutorial-with-verified-steps` | Use when the user wants a tutorial that readers can complete without undocumented gaps. |
| `write-a-use-case-walkthrough` | Use when the user wants an end-to-end scenario that shows how a product supports a real goal. |
| `write-an-announcement-about-a-change` | Use when the user wants an announcement that tells customers about a product or policy change. |
| `write-an-onboarding-guide-for-users` | Use when the user wants an onboarding guide that helps new users reach an early success. |
