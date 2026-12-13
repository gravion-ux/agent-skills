---
name: build-a-zero-based-budget
description: Build a zero-based budget where every unit of income has a named job. Use when the user wants a monthly budget that assigns every pound or dollar a purpose.
license: MIT
metadata:
  domain: personal-finance
  tags: budget, money, planning
  triggers: zero based budget; budget where every dollar has a job; assign all of my income
---

# Build a zero-based budget where every unit of income has a named job

## Purpose

Build a zero-based budget where every unit of income has a named job.

## When to use

Use when the user wants a monthly budget that assigns every pound or dollar a purpose.

## When NOT to use

Do not use this for company accounting or tax filing; use finance-accounting instead.

## Inputs required

- The income, the bills and the goals
- The time horizon and the risk tolerance
- The jurisdiction for tax and benefit rules

## Procedure

1. List the actual take-home income from the last three payslips.
2. List every recurring outgoing cost with its amount and due date.
3. Set aside savings, debt payments and a buffer before flexible spending.
4. Give the remaining amount to the flexible categories the user actually uses.
5. Check that the assigned amounts sum exactly to the take-home income.

## Output contract

A prioritised plan with a budget breakdown, an emergency buffer target and the next concrete action.

## Validation checklist

- [ ] The plan balances on the real numbers
- [ ] High-interest debt is addressed first if it exists
- [ ] Tax or benefit claims are flagged for verification

## Safety notes

Never give personalised tax or investment advice as if it were professional advice, and never ask for account numbers or credentials.

## Related skills

- `build-a-personal-cash-flow-forecast`
- `check-a-fee-and-charger-in-a-subscription`
- `pay-down-debt-with-a-plan`
