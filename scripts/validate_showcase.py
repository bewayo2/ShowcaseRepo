#!/usr/bin/env python3
"""Check public Showcase references against the approved project allowlist.

No third-party Python packages or GitHub tokens are needed.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OWNER = "bewayo2"
LINK = re.compile(r"https?://github\.com/" + OWNER + r"/([A-Za-z0-9_.-]+)", re.I)
ENTRY = re.compile(r"^  - name: ([A-Za-z0-9_.-]+)\s*$")
VISIBILITY = re.compile(r"^    visibility: (public|private)\s*$")
COUNT_ROW = re.compile(r"^\| (Approved (?:public |private )?project repositories(?: in this Showcase)?) \| (\d+) \|$")
MAIN_COUNT = re.compile(
    r"\*\*Approved portfolio inventory, checked [^:]+:\*\* "
    r"(\d+) project repositories, \*\*(\d+) public\*\* and \*\*(\d+) private\*\*"
)

def main() -> int:
    errors: list[str] = []
    raw = (ROOT / "SHOWCASE_PROJECTS.yml").read_text(encoding="utf-8")
    if "repository_owner: bewayo2" not in raw or "schema_version: 1" not in raw:
        errors.append("Allowlist is missing expected owner/schema fields.")
    approved: dict[str, str] = {}
    pending = None
    for line in raw.splitlines():
        name = ENTRY.fullmatch(line)
        vis = VISIBILITY.fullmatch(line)
        if name:
            if pending is not None:
                errors.append(f"Missing visibility for previous approved project.")
            pending = name.group(1)
        elif vis:
            if pending is None:
                errors.append("Orphan visibility entry.")
                continue
            key = pending.lower()
            if key in approved:
                errors.append("Duplicate project entry in allowlist.")
            approved[key] = vis.group(1)
            pending = None
    if pending:
        errors.append("Final approved project lacks a visibility field.")
    if not approved:
        errors.append("No approved projects found.")
    if "showcaserepo" in approved:
        errors.append("The index repository must not count as a project.")

    docs = [ROOT / "README.md", ROOT / "PROJECT_INVENTORY.md"]
    docs.extend(sorted(ROOT.glob("*/README.md")))
    index = (ROOT / "PROJECT_INVENTORY.md").read_text(encoding="utf-8")
    index_refs = {s.lower() for s in LINK.findall(index) if s.lower() != "showcaserepo"}
    unlisted = sorted(set(approved) - index_refs)
    if unlisted:
        errors.append(f"{len(unlisted)} approved project(s) missing from selected inventory: " + ", ".join(unlisted))
    nonapproved = sorted(index_refs - set(approved))
    if nonapproved:
        errors.append(f"Selected inventory references {len(nonapproved)} nonapproved repository link(s).")

    for path in docs:
        if not path.exists():
            errors.append(f"Missing public document: {path.relative_to(ROOT)}")
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for project in LINK.findall(line):
                if project.lower() not in approved and project.lower() != "showcaserepo":
                    errors.append(f"{path.relative_to(ROOT)}:{lineno}: nonapproved repository link")

    n = len(approved)
    p = sum(value == "public" for value in approved.values())
    q = n - p
    rows: dict[str, int] = {}
    for line in index.splitlines():
        found = COUNT_ROW.fullmatch(line.strip())
        if found:
            rows[found.group(1)] = int(found.group(2))
    for label, expected in {
        "Approved project repositories in this Showcase": n,
        "Approved public project repositories": p,
        "Approved private project repositories": q,
    }.items():
        if rows.get(label) != expected:
            errors.append(f"Inventory statistic mismatch for {label!r} (expected {expected}).")

    main_doc = (ROOT / "README.md").read_text(encoding="utf-8")
    hit = MAIN_COUNT.search(main_doc)
    if not hit or tuple(map(int, hit.groups())) != (n, p, q):
        errors.append(f"Portfolio README counts do not match allowlist ({n}/{p}/{q}).")
    if "SunshineDentalBooking" not in main_doc or "SunshineDentalSite" not in main_doc:
        errors.append("Approved featured practice case is missing one of its component links.")
    if errors:
        for msg in errors:
            print("FAIL:", msg, file=sys.stderr)
        return 1
    print(f"PASS: {n} approved project repositories ({p} public, {q} private); all document links and counts checked.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
