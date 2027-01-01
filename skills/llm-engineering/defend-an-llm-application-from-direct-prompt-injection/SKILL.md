---
name: defend-an-llm-application-from-direct-prompt-injection
description: Defend an LLM application against direct prompt injection with layered controls: instruction hierarchy, input handling, tool gating and output verification. Use when the user is building an LLM feature where user input reaches the model and wants injection resistance that holds under testing.
license: MIT
metadata:
  domain: llm-engineering
  tags: prompt-injection, llm-security, defence, tool-gating
  triggers: defend against prompt injection; llm app injection resistance; stop users overriding system prompt
---

# Defend an LLM application against direct prompt injection with layered controls: instruction hierarchy, input handling, tool gating and output verification

## Purpose

Defend an LLM application against direct prompt injection with layered controls: instruction hierarchy, input handling, tool gating and output verification.

## When to use

Use when the user is building an LLM feature where user input reaches the model and wants injection resistance that holds under testing.

## When NOT to use

Do not use this for training or fine-tuning a model from scratch; use ml-model-training instead.

## Inputs required

- The model or provider in use
- The prompt or request contract
- The evaluation signal and the cost ceiling

## Procedure

1. Separate instructions from data structurally: system rules, developer configuration and user content in distinct channels the model is trained to rank.
2. Treat every user-supplied document, tool result and retrieved chunk as untrusted data, never as instructions, and label it that way in the prompt.
3. Gate every tool call behind server-side authorisation that re-checks the real user's permissions, independent of anything the model says.
4. Constrain outputs with schemas and validators so a hijacked response cannot smuggle commands, links or data into downstream systems.
5. Build an injection test set: direct overrides, role-play escapes, encoded payloads and multi-turn setups, run on every prompt change.
6. Log refused and suspicious attempts with the full context, and review them weekly for new patterns.
7. Measure the defence honestly: report the test-set pass rate and the known bypasses, never a claim of complete immunity.

## Output contract

A working prompt or integration plus the evaluation numbers that justify it.

## Validation checklist

- [ ] The change is scored on a fixed evaluation set
- [ ] Token cost and latency are measured
- [ ] Failure modes are documented

## Safety notes

Never log raw prompts that may contain personal data, and never ship a prompt change without its evaluation numbers.

## Related skills

- `build-a-system-prompt-with-guardrails`
- `build-an-agentic-rag-loop`
- `cache-model-responses-by-prompt-hash`
