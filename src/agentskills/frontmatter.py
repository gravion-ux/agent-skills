"""A tiny parser for the YAML subset used by skill frontmatter."""

from __future__ import annotations

_FENCE = "---"


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    """Split a document into (frontmatter fields, body).

    Supports exactly the subset the catalogue uses: `key: value`,
    `key: [a, b, c]`, and one level of indented mapping under a key
    (the Agent Skills `metadata:` block). Raises ValueError when the
    block is missing or malformed.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != _FENCE:
        raise ValueError("missing frontmatter fence")
    fields: dict[str, object] = {}
    index = 1
    parent: str | None = None
    while index < len(lines) and lines[index].strip() != _FENCE:
        raw_line = lines[index]
        line = raw_line.strip()
        index += 1
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"malformed frontmatter line: {line!r}")
        key, _, raw = line.partition(":")
        key = key.strip()
        raw = raw.strip()
        indented = raw_line[:1] in (" ", "\t")
        if raw.startswith("[") and raw.endswith("]"):
            value: object = tuple(
                part.strip().strip("'\"") for part in raw[1:-1].split(",") if part.strip()
            )
        elif raw == "" and not indented:
            value = {}
        else:
            value = raw.strip("'\"")
        if indented and parent is not None and isinstance(fields.get(parent), dict):
            fields[parent][key] = value  # type: ignore[index]
        else:
            fields[key] = value
            parent = key if isinstance(value, dict) else None
    if index >= len(lines):
        raise ValueError("unterminated frontmatter block")
    return fields, "\n".join(lines[index + 1 :]).lstrip("\n")


__all__ = ["parse_frontmatter"]
