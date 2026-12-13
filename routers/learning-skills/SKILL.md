---
name: router-learning-skills
description: Route work in the Learning and study domain to the right leaf skill. Use when a task clearly belongs to learning-skills.
license: MIT
metadata:
  domain: learning-skills
  tags: router, routing, learning-skills
  triggers: route a learning-skills task; which learning-skills skill should I use
---

# Learning and study router

## Purpose

List every leaf skill in the learning-skills domain and say when to prefer each one, so the master skill can pick a chain without loading the whole catalogue.

## When to use

Use when the task is clearly inside learning-skills and the master skill needs the structural neighbours of a shortlisted skill.

## When NOT to use

Do not use this for producing a training artefact for a team; use technical-writing instead.

## Inputs required

- The learner's level and goal
- The time available
- The practice or assessment that proves learning

## Procedure

1. Read the task and the domain framing above.
2. Scan the skill table below and shortlist at most five candidates.
3. Drop any candidate whose When NOT to use clause rules it out.
4. Order the survivors from most specific to most general.
5. Recommend one primary skill and at most three supporting skills.

## Output contract

A study plan with exercises, a checkpoint schedule and a self-test.

## Validation checklist

- [ ] The plan has a measurable outcome
- [ ] Practice starts before the reading ends
- [ ] There is a way to check retention

## Safety notes

Never present unverified claims about a topic as established fact.

## Related skills

- `master`

## Skills in this domain

| Skill | Use when |
|---|---|
| `build-a-two-week-study-plan` | Use when the user wants a structured plan to learn a topic in a fixed amount of time. |
| `build-learning-feedback-loop` | Use when the user wants a repeatable cycle for improving between practice sessions. |
| `build-spaced-repetition-deck` | Use when the user wants an agent to turn study notes into reviewable flashcards. |
| `create-learning-concept-map` | Use when the user needs to see the structure and dependencies within a topic. |
| `design-ten-minute-drill` | Use when the user wants a short practice activity for immediate learning. |
| `generate-practice-quiz` | Use when the user wants an agent to create questions from a set of study notes. |
| `grade-practice-answers` | Use when the user wants feedback on answers to completed practice questions. |
| `plan-mastery-project` | Use when the user wants a multi-session project to prove practical mastery. |
| `run-knowledge-check` | Use when the user wants a quick check of what they can recall unaided. |
| `run-weekly-learning-review` | Use when the user wants to review the past week and choose what to study next. |
| `schedule-study-reminder` | Use when the user wants recurring reminders for study and practice sessions. |
| `set-weekly-learning-goal` | Use when the user needs a measurable goal for one week of study. |
| `study-with-worked-examples` | Use when the user is learning a procedural skill — maths, programming, a language pattern — and keeps failing problems they have only read about. |
| `trace-skill-learning-path` | Use when the user needs a staged path from beginner knowledge to independent skill use. |
| `write-revision-notes` | Use when the user needs concise notes for revisiting a topic before an assessment. |
