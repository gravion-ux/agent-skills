---
name: router-business-ops
description: Route work in the Business operations domain to the right leaf skill. Use when a task clearly belongs to business-ops.
license: MIT
metadata:
  domain: business-ops
  tags: router, routing, business-ops
  triggers: route a business-ops task; which business-ops skill should I use
---

# Business operations router

## Purpose

List every leaf skill in the business-ops domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside business-ops and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for a single customer conversation; use communication instead.

## Inputs required

- The process being run
- The inputs and who supplies them
- The service level the process must meet

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A documented operating procedure with owners, inputs, steps and the metrics it is judged on.

## Validation checklist

- [ ] Every step has an owner
- [ ] The failure path is documented
- [ ] The metric that proves the process works is named

## Safety notes

Never change a financial, legal or contractual step without the owner's approval.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `check-compliance-with-a-process` | Use when the user needs to verify that a process followed its documented controls. |
| `collect-and-organise-business-feedback` | Use when the user needs to turn scattered stakeholder feedback into actionable business insight. |
| `delegate-a-task-with-a-clear-outcome` | Use when the user needs to hand work to another person or agent. |
| `document-a-business-process` | Use when the user needs a repeatable record of how a business process runs. |
| `find-the-bottleneck-in-a-process` | Use when the user needs to identify the constraint that limits a process. |
| `follow-up-on-a-meeting-commitment` | Use when the user needs to ensure an agreed meeting action is completed. |
| `forecast-next-quarter-operating-costs` | Use when the user needs a forward estimate of business operating costs. |
| `give-status-on-a-blocked-task` | Use when the user needs to communicate the status and impact of blocked work. |
| `make-a-decision-with-limited-information` | Use when the user must choose a course of action before all information is available. |
| `manage-a-vendor-renewal` | Use when the user needs to prepare or decide a time-bound vendor renewal. |
| `map-a-process-from-start-to-finish` | Use when the user needs an end-to-end view of how work moves through a process. |
| `offboard-a-team-member-smoothly` | Use when the user needs to offboard a departing team member without operational gaps. |
| `onboard-a-new-hire-to-the-business` | Use when the user needs to bring a new team member into business operations safely. |
| `plan-a-week-of-focused-work` | Use when the user needs to schedule a week's work around priorities and capacity. |
| `prepare-a-budget-proposal` | Use when the user needs to request funding or an allocation change for a business period. |
| `prepare-a-decision-brief` | Use when the user needs decision-makers to evaluate a consequential business choice. |
| `prepare-a-team-meeting-agenda` | Use when the user needs to organize a structured team meeting. |
| `prioritise-a-backlog-of-tasks` | Use when the user needs to order a backlog into a defensible next set of work. |
| `reconcile-a-monthly-expense-report` | Use when the user needs to reconcile a monthly expense report for review or approval. |
| `run-a-daily-standup` | Use when the user needs to run a recurring team status meeting. |
| `run-a-retrospective-on-a-workstream` | Use when the user wants to improve how a completed or paused workstream ran. |
| `run-a-small-process-improvement` | Use when the user wants to improve one practical process without launching a large redesign. |
| `run-a-vendor-selection-check` | Use when the user needs to evaluate a vendor against operational and procurement criteria. |
| `summarise-a-meeting-for-a-stakeholder` | Use when the user needs a stakeholder-focused summary rather than full meeting minutes. |
| `track-a-budget-in-a-spreadsheet` | Use when the user needs to maintain an operational budget in a spreadsheet. |
| `triage-an-inbox-to-action-items` | Use when the user needs to convert a busy inbox into a clear action list. |
| `write-a-business-case-for-a-project` | Use when the user needs to justify a project investment before a funding decision. |
| `write-a-standard-operating-procedure` | Use when the user needs a consistent procedure others can execute without improvisation. |
| `write-a-weekly-business-update` | Use when the user needs a concise status update for business stakeholders. |
| `write-meeting-minutes-with-action-items` | Use when the user needs accurate minutes and accountable follow-up from a meeting. |
