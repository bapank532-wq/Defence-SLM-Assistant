
import json
import re
from pathlib import Path

GLOSSARY = Path(__file__).resolve().parents[1] / "data" / "glossary.json"


def load_glossary(path=GLOSSARY):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def expand_acronyms(text, glossary=None):
    glossary = glossary or load_glossary()

    out = text
    found = []

    for term in sorted(glossary, key=len, reverse=True):
        pattern = re.compile(
            rf"(?<![A-Za-z0-9]){re.escape(term)}(?![A-Za-z0-9])",
            re.I
        )

        source = out
        hits = list(pattern.finditer(source))

        if not hits:
            continue

        entry = glossary[term]
        expansion = entry["expansion"]

        def replace_match(match):
            prefix = source[:match.start()]
            suffix = source[match.end():]

            already_before = re.search(
                rf"{re.escape(expansion)}\s*\(\s*$",
                prefix,
                re.I
            )

            already_after = re.match(
                rf"\s*\(\s*{re.escape(expansion)}\s*\)",
                suffix,
                re.I
            )

            if already_before or already_after:
                return match.group(0)

            return f"{match.group(0)} ({expansion})"

        out = pattern.sub(replace_match, source)

        found.append({
            "term": term,
            "expansion": expansion,
            "count": len(hits),
            "context_note": entry.get("context", ""),
            "source_status": entry.get("source_status", "UNVERIFIED")
        })

    known = {x.upper() for x in glossary}

    candidates = sorted(
        set(re.findall(r"\b[A-Z][A-Z0-9]{1,7}\b", text))
    )

    ignored = {
        "THE", "AND", "FOR", "NOT",
        "FROM", "WITH", "THIS", "THAT"
    }

    return {
        "expanded_text": out,
        "found": found,
        "unknown_candidates": [
            x for x in candidates
            if x not in known and x not in ignored
        ]
    }
