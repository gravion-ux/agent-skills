---
name: sync-a-developer-profile-across-platforms
description: Sync a developer's public profiles across platforms so name, role, counts and links match everywhere, verified live on each surface. Use when the user wants every public profile to tell the same current story with no stale counts or ended roles still showing.
license: MIT
metadata:
  domain: dev-experience
  tags: profile, portfolio, sync, identity
  triggers: sync developer profiles everywhere; update all my profiles; profile counts are stale
---

# Sync a developer's public profiles across platforms so name, role, counts and links match everywhere, verified live on each surface

## Purpose

Sync a developer's public profiles across platforms so name, role, counts and links match everywhere, verified live on each surface.

## When to use

Use when the user wants every public profile to tell the same current story with no stale counts or ended roles still showing.

## When NOT to use

Do not use this for a one-off local script; use software-engineering instead.

## Inputs required

- The recurring friction the team hits
- Who experiences it and how often
- The tooling already in place

## Procedure

1. List every surface first: code host, portfolio, professional network, writing platforms, bounty profiles and social accounts.
2. Verify the source-of-truth facts live before editing: project counts, credits, current role and links, never from memory.
3. Write one canonical identity line and reuse it verbatim, so search engines see the same entity everywhere.
4. Update one surface at a time and read it back publicly, because a saved edit that does not render is not done.
5. End finished roles with their real end date instead of deleting history, and remove stale claims that no longer verify.
6. Record what each surface now shows and which ones are blocked on sign-in, with the exact step needed to unblock them.
7. Re-check the whole set after any credit, role or count change, on the same day it changes.

## Output contract

A working tool, template or command plus the documentation and adoption note.

## Validation checklist

- [ ] The friction is measured before and after
- [ ] The new path is documented and discoverable
- [ ] It does not add a step to the critical path

## Safety notes

Never change a shared default that silently affects every developer without a migration note.

## Related skills

- `onboard-a-new-developer-in-a-week`
- `write-a-developer-cli-wrapper`
- `write-a-developer-onboarding-checklist`
