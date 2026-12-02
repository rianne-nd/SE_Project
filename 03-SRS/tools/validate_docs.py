#!/usr/bin/env python3
"""Validate the deliverable Markdown files.

Run from anywhere:
    python 03-SRS/tools/validate_docs.py

Checks:
1. No em dash, en dash, or semicolon in prose outside fenced code.
2. Every local Markdown link resolves, including heading anchors.
3. Every Mermaid block is bracket-balanced, every subgraph has an end, and
   every guarded branch starts from a diamond.
4. The requirement counts match the SRS baseline.

Exit code 0 means every check passed.
"""

from __future__ import annotations

import re
import sys
import urllib.parse
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
SRS = BASE / "03-SRS" / "SRS.md"

EXPECTED = {
    "FR": 45,
    "NFR": 30,
    "UC": 10,
    "entities": 17,
}

MERMAID_FILES = [
    BASE / "03-SRS" / "R5-Steps-For-Aurora.md",
    BASE / "02-Diagrams" / "Blueprint-SDD-Diagrams.md",
    BASE / "02-Diagrams" / "Blueprint-SRS-Diagrams.md",
]

# Verbatim transcriptions of submitted images. They record the punctuation of
# the artefacts they transcribe, so the deliverable-prose punctuation rule
# does not apply. The link check still covers them.
PUNCTUATION_EXEMPT = [
    BASE / "02-Diagrams" / "fishbone_diagram_root_cause_analysis.md",
    BASE / "02-Diagrams" / "use_case_diagram_system_functional_overview.md",
]


def deliverable_files() -> list[Path]:
    files: list[Path] = []
    for folder in ["03-SRS", "02-Diagrams", "04-SDD", "05-STP"]:
        files.extend(sorted((BASE / folder).glob("*.md")))
    for name in [
        "PROJECT-INDEX.md",
        "PROJECT-CHECKLIST.md",
        "PROJECT-TIMELINE.md",
        "PROJECT-MEMORY.md",
        "HANDOFF-TO-NEXT-HARNESS.md",
        "DECISIONS-NEEDED.md",
        "README.md",
    ]:
        path = BASE / name
        if path.exists():
            files.append(path)
    return files


def prose_lines(text: str):
    """Yield line numbers and text outside fenced code blocks."""
    in_fence = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        yield number, re.sub(r"`[^`]*`", "", line)


def slug(title: str) -> str:
    value = title.lower()
    value = re.sub(r"[^\w\s-]", "", value)
    return re.sub(r"\s+", "-", value.strip())


def heading_slugs(text: str) -> list[str]:
    return [slug(match) for match in re.findall(r"^#{1,6}\s+(.+)$", text, re.M)]


def check_punctuation(files: list[Path]) -> list[str]:
    problems = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for number, line in prose_lines(text):
            if "data:image" in line:
                continue
            for char, name in [("\u2013", "en dash"), ("\u2014", "em dash"), (";", "semicolon")]:
                if char in line:
                    problems.append(f"{path.relative_to(BASE)}:{number}: {name}")
    return problems


def check_links(files: list[Path]) -> list[str]:
    problems = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", text):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            if target.startswith("#"):
                fragment = target[1:]
                if fragment.startswith("L") and fragment[1:].isdigit():
                    continue
                if fragment not in heading_slugs(text):
                    problems.append(f"{path.relative_to(BASE)}: missing anchor {target}")
                continue
            target_path, _, fragment = target.partition("#")
            target_path = urllib.parse.unquote(target_path)
            resolved = (path.parent / target_path).resolve()
            if not resolved.exists():
                problems.append(f"{path.relative_to(BASE)}: missing file {target}")
                continue
            if fragment and not (fragment.startswith("L") and fragment[1:].isdigit()):
                try:
                    target_text = resolved.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    continue
                if fragment not in heading_slugs(target_text):
                    problems.append(f"{path.relative_to(BASE)}: missing heading {target}")
    return problems


def check_mermaid() -> tuple[int, list[str]]:
    problems = []
    block_count = 0
    for path in MERMAID_FILES:
        text = path.read_text(encoding="utf-8")
        blocks = re.findall(r"```mermaid\n(.*?)```", text, re.S)
        block_count += len(blocks)
        for index, block in enumerate(blocks, 1):
            lines = block.splitlines()
            subgraphs = sum(1 for line in lines if re.match(r"\s*subgraph\b", line))
            ends = sum(1 for line in lines if line.strip() == "end")
            if subgraphs != ends:
                problems.append(
                    f"{path.relative_to(BASE)} block {index}: {subgraphs} subgraph, {ends} end"
                )
            for number, line in enumerate(lines, 1):
                for left, right, name in [("[", "]", "square"), ("(", ")", "round"), ("{", "}", "curly")]:
                    if line.count(left) != line.count(right):
                        problems.append(
                            f"{path.relative_to(BASE)} block {index} line {number}: {name} bracket"
                        )
            definitions: dict[str, str] = {}
            for line in lines:
                for match in re.finditer(r"([A-Za-z][A-Za-z0-9_]*)\s*([\[\(\{])", line):
                    definitions[match.group(1)] = match.group(2)
            for number, line in enumerate(lines, 1):
                for match in re.finditer(r"([A-Za-z][A-Za-z0-9_]*)\s*-->\|", line):
                    source = match.group(1)
                    if source not in definitions or definitions[source] != "{":
                        problems.append(
                            f"{path.relative_to(BASE)} block {index} line {number}: "
                            f"guard from non-diamond {source}"
                        )
    return block_count, problems


def count_requirements() -> dict[str, int]:
    text = SRS.read_text(encoding="utf-8")
    entities_section = text[text.index("### 6.1 Entities") : text.index("### 6.2")]
    return {
        "FR": len(re.findall(r"^\| \*\*FR-[A-Z]{2}-\d{2}\*\* \|", text, re.M)),
        "NFR": len(re.findall(r"^\| \*\*NFR-[A-Z]+-\d{2}\*\* \|", text, re.M)),
        "UC": len(re.findall(r"^#### UC-\d{2} ", text, re.M)),
        "entities": len(re.findall(r"^\| \*\*[A-Za-z]+\*\* \|", entities_section, re.M)),
    }


def main() -> int:
    files = deliverable_files()
    punctuation = check_punctuation([f for f in files if f not in PUNCTUATION_EXEMPT])
    links = check_links(files)
    mermaid_count, mermaid = check_mermaid()
    counts = count_requirements()

    print(f"Files checked: {len(files)}")
    print(f"Punctuation problems: {len(punctuation)}")
    for item in punctuation:
        print(f"  {item}")
    print(f"Link problems: {len(links)}")
    for item in links:
        print(f"  {item}")
    print(f"Mermaid blocks: {mermaid_count}, problems: {len(mermaid)}")
    for item in mermaid:
        print(f"  {item}")
    print(
        "Counts: "
        f"FR {counts['FR']}, NFR {counts['NFR']}, UC {counts['UC']}, entities {counts['entities']}"
    )
    print(
        "Baseline: "
        f"FR {EXPECTED['FR']}, NFR {EXPECTED['NFR']}, UC {EXPECTED['UC']}, "
        f"entities {EXPECTED['entities']}"
    )

    failed = bool(punctuation or links or mermaid) or counts != EXPECTED
    print("Result:", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
