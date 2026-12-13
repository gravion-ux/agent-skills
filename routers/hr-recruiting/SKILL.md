---
name: router-hr-recruiting
description: Route work in the HR and recruiting domain to the right leaf skill. Use when a task clearly belongs to hr-recruiting.
license: MIT
metadata:
  domain: hr-recruiting
  tags: router, routing, hr-recruiting
  triggers: route a hr-recruiting task; which hr-recruiting skill should I use
---

# HR and recruiting router

## Purpose

List every leaf skill in the hr-recruiting domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside hr-recruiting and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for an onboarding checklist for an existing employee; use business-ops instead.

## Inputs required

- The role, the team and the hiring stage
- The candidate material in scope
- The evaluation criteria and the decision timeline

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A structured evaluation or hiring artefact that applies the stated criteria consistently.

## Validation checklist

- [ ] Every criterion is applied to every candidate
- [ ] The decision is traceable to the criteria
- [ ] Personal data is limited to what the process needs

## Safety notes

Never make a hiring decision without human review, and never infer protected attributes from a CV.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `build-a-structured-interview-plan` | Use when the user wants to design the interviews for a hiring stage. |
| `design-a-take-home-test` | Use when the user wants to assess a candidate's skills with a practical exercise. |
| `make-a-hiring-decision-without-bias` | Use when the user has to choose between candidates and is worried about bias. |
| `measure-recruiting-funnel-health` | Use when the user wants to know where a hiring process is losing candidates. |
| `negotiate-an-offer` | Use when the user is discussing package details with a candidate who has an offer. |
| `offboard-an-employee-safely` | Use when the user is handling a resignation or a departure. |
| `onboard-a-new-hire-in-week-one` | Use when the user is preparing for a new starter joining the team. |
| `plan-a-performance-review-cycle` | Use when the user wants to organise a performance review cycle for a team. |
| `plan-a-team-restructure` | Use when the user needs to change the shape or the roles of a team. |
| `run-a-first-round-phone-screen` | Use when the user is conducting the first conversation with a candidate. |
| `run-a-pip-conversation` | Use when the user has to tell an employee their performance is below what the role requires. |
| `run-an-onsite-interview-loop` | Use when the user is organising a full onsite day for a candidate. |
| `screen-resumes-against-a-role` | Use when the user needs to reduce a pile of applications to a shortlist. |
| `set-up-a-probation-review` | Use when the user needs to plan an end-of-probation conversation. |
| `write-a-job-description` | Use when the user wants to open a role and needs a job description to publish. |
| `write-an-offer-letter` | Use when the user has agreed a package and needs to put the offer in writing. |
| `write-candidate-feedback` | Use when the user needs to write the feedback that accompanies a hiring decision. |
| `write-performance-feedback` | Use when the user needs to give written feedback on someone's work. |
