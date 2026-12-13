# Skill packs

Installing the whole catalogue costs roughly 100 tokens of name+description
metadata per skill — over 120k tokens before any work starts. Packs are the
fix: curated subsets of 10–30 skills that an agent (or a human) installs for
one job, routed from the slim public [`index.json`](../index.json) instead of
the full catalogue.

## Format

One JSON manifest per pack, `packs/<pack-name>.json`:

```json
{
  "name": "security",
  "title": "Security & Bug Bounty Pack",
  "description": "What this pack is for, in one or two sentences.",
  "domain": "security",
  "skill_count": 30,
  "skills": [
    { "name": "triage-a-security-finding",
      "path": "skills/security/triage-a-security-finding/SKILL.md" }
  ]
}
```

Rules:

- Every `name` must exist in `index.json` and every `path` must point at the
  real generated `SKILL.md` (enforced by `tests/test_public_index.py`).
- 10–30 skills per pack. A pack is an opinionated shortlist, not a domain
  dump — if everything is in the pack, the pack does nothing.
- Skills may appear in several packs; packs are views over the catalogue,
  never copies of it. The catalogue in `catalog/source/` stays the single
  source of truth.
- Order skills as a workflow (hunt → verify → report), not alphabetically.

## Packs

| Pack | Skills | For |
|---|---:|---|
| [`security.json`](security.json) | 30 | Bug bounty hunting, pentest scoping, fixing classic web flaws, secrets & supply-chain hygiene |

## Planned packs

Proposals, in priority order — each lands as its own manifest once curated:

1. **wordpress-audit** — plugin/theme review, CVE triage, hardening checks.
2. **mcp-and-agent-security** — auditing MCP servers, skill packages and
   agent tool permissions before trusting them.
3. **api-security** — authn/authz, object-level authorisation, rate limits,
   webhook and session handling for API-first products.
4. **voice-and-audio** — singing/voice production workflows (guide vocal,
   conversion, mix) for CPU-only setups.
5. **indie-shipping** — the smallest set that takes a solo project from idea
   to released, for users who want one pack and nothing else.

## How a router uses this

1. Load `index.json` (name, description, domain, path per skill).
2. If the user picked a pack, restrict candidates to that manifest.
3. Rank by description/trigger match, load only the winning `SKILL.md`
   bodies. Progressive disclosure keeps the rest of the catalogue at zero
   token cost until needed.
