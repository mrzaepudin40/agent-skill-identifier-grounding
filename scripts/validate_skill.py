#!/usr/bin/env python3
"""Validate the Identifier Grounding skill package.

Checks SKILL.md frontmatter, required sections, and that README badges
point at this repository. Exits non-zero on the first problem found.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
REPO = "mrzaepudin40/agent-skill-identifier-grounding"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def main() -> None:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    if not skill.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    frontmatter = skill.split("---", 2)[1]
    for field in ("name:", "description:"):
        if field not in frontmatter:
            fail(f"SKILL.md frontmatter is missing {field}")
    if "name: identifier-grounding" not in frontmatter:
        fail("SKILL.md frontmatter name must be identifier-grounding")

    for section in (
        "## 1. Inventory the identifiers before you write",
        "## 2. Attach a source to every identifier",
        "## 3. Copy character for character, never retype from memory",
        "## 4. Never complete a partial identifier by pattern",
        "## 5. Re-read the source when it is no longer in front of you",
        "## 6. Handle the unsourced identifier honestly",
        "## 7. Match the stakes to the check",
        "## Output format",
        "## Rules",
    ):
        if section not in skill:
            fail(f"SKILL.md is missing section: {section}")

    if "img.shields.io" not in readme:
        fail("README.md has no shields.io badges")
    if REPO not in readme:
        fail(f"README.md badges do not point at {REPO}")
    if "Validator-Passing" not in readme:
        fail("README.md is missing the validator badge")
    if "Daily%20Drop-%23018" not in readme:
        fail("README.md is missing the Daily Drop #018 badge")
    if "```mermaid" not in readme:
        fail("README.md is missing the mermaid workflow diagram")
    for heading in ("## 🚀 Quick start", "## 📤 Output contract",
                    "## ✅ Quality checklist"):
        if heading not in readme:
            fail(f"README.md is missing section: {heading}")

    for path in ("LICENSE", "examples/example.md"):
        if not (ROOT / path).is_file():
            fail(f"missing required file: {path}")
    if (ROOT / ".github" / "workflows").exists():
        fail(".github/workflows must not be included")

    print("OK: skill package is valid")


if __name__ == "__main__":
    main()
