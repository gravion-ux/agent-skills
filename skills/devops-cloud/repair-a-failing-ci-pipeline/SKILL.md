---
name: repair-a-failing-ci-pipeline
description: Repair a red CI pipeline by reproducing the failure locally, fixing the root cause, and verifying green on the final commit before moving on. Use when the user's continuous integration is failing and they want the pipeline green again without masking the real defect.
license: MIT
metadata:
  domain: devops-cloud
  tags: ci, pipeline, repair, green-build
  triggers: repair a failing ci pipeline; fix red ci builds; ci is failing how to fix
---

# Repair a red CI pipeline by reproducing the failure locally, fixing the root cause, and verifying green on the final commit before moving on

## Purpose

Repair a red CI pipeline by reproducing the failure locally, fixing the root cause, and verifying green on the final commit before moving on.

## When to use

Use when the user's continuous integration is failing and they want the pipeline green again without masking the real defect.

## When NOT to use

Do not use this for application code changes; use software-engineering instead.

## Inputs required

- The target environment and its account
- The desired end state
- The rollback window and the budget ceiling

## Procedure

1. Read the failing job's log to the first real error, ignoring cascade failures and deprecation warnings.
2. Reproduce the exact failing command locally with the same versions the pipeline pins, and confirm it fails the same way.
3. Classify the cause honestly: code defect, test defect, environment drift or flaky infrastructure, with the evidence for the class.
4. Fix the root cause in the smallest change that addresses it, adding a regression test when the defect is in code.
5. Run the repository's full test suite locally and publish only when it passes, one repository at a time.
6. Verify the pipeline is green on the final commit, including lint, secret scan and code-scanning jobs, not just the test job.
7. Record the failure class and fix in the project log so the same red pipeline is recognised instantly next time.

## Output contract

Applied infrastructure changes plus the state diff, the rollback path and the verification output.

## Validation checklist

- [ ] The plan was reviewed before it was applied
- [ ] The rollback path was tested or proven
- [ ] Cost and quota impact is known

## Safety notes

Never apply a destructive infrastructure change without explicit confirmation and a rollback plan.

## Related skills

- `set-up-a-ci-pipeline-for-a-service`
- `set-up-a-cd-pipeline-with-safe-rollouts`
- `apply-a-cost-budget-to-cloud-resources`
