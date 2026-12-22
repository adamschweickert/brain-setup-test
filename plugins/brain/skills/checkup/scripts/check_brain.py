#!/usr/bin/env python3
"""Read-only health check for an AI Brain folder. Standard library only.

  python3 check_brain.py FOLDER [--json] [--today YYYY-MM-DD]

Exit code: 0 healthy, 1 needs attention, 2 not a Brain folder.
"""
import argparse
import datetime as dt
import json
import re
import sys
import unicodedata
import urllib.parse
from pathlib import Path

FOLDERS = ["People", "Projects", "Decisions", "Companies", "Meetings", "Daily", "Knowledge", "MOCs"]
TAGGED = ["People", "Projects", "Decisions", "Companies", "Meetings", "Knowledge"]
HUBBED = ["People", "Projects", "Decisions", "Companies"]
IDENTITY = ["user.md", "soul.md", "identity.md"]
TEMPLATE_LINE = "The daily sweep logs what it filed here."
NOT_NOTES = {"README.md", "People to talk about.md", "My connected apps.md"}
SYNCED = ["onedrive", "dropbox", "google drive", "googledrive", "mobile documents", "icloud", "cloudstorage"]


unreadable = []


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig", errors="replace")
    except OSError:
        if path.name not in unreadable:
            unreadable.append(path.name)
        return ""


def plain(name):
    """Same name, however the computer stores accents and capitals."""
    return unicodedata.normalize("NFC", name).strip().lower()


def sections(text, heading):
    """Everything under each heading that matches, joined."""
    found = re.findall(r"^#{1,6} %s[ \t]*\n(.*?)(?=^#{1,6} |\Z)" % heading, text, re.M | re.S | re.I)
    return "\n".join(f.strip() for f in found).strip()


def tags(text):
    """The business: values in a note's properties, as a list or on one line."""
    front = re.match(r"---\n(.*?)\n---", text, re.S)
    if not front:
        return []
    m = re.search(r"^business:[ \t]*(.*(?:\n[ \t]*-[ \t]+.*)*)", front.group(1), re.M | re.I)
    if not m:
        return []
    lines = [re.sub(r"[ \t]#[ \t].*$", "", line) for line in m.group(1).split("\n")]
    parts = re.split(r"[,\n]|^[ \t]*-[ \t]+", "\n".join(lines), flags=re.M)
    return [t for t in (plain(p.strip("\"' []#")) for p in parts) if t]


def links(text):
    """Names of the notes a note links to, in either link style."""
    out = [re.split(r"\\?\||#", l)[0] for l in re.findall(r"\[\[(.+?)\]\]", text)]
    out += [urllib.parse.unquote(l.split("#")[0]) for l in re.findall(r"\]\(<?([^)>]+?\.md(?:#[^)>]*)?)>?\)", text)]
    return {plain(re.sub(r"\.md$", "", l.strip().split("/")[-1], flags=re.I)) for l in out}


def waiting(text):
    """True when something under the review heading hasn't been answered."""
    lines = [l.strip(" -*\t") for l in sections(text, r"For .+? to review").splitlines()]
    return any(l and not re.match(r"(nothing|none|n/a)\b", l, re.I) and "answered" not in l.lower() for l in lines)


def notes(folder):
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.rglob("*.md") if not p.is_dir() and p.name not in NOT_NOTES)


def inspect(root, today):
    brain = root / "Brain"
    problems, facts = [], {}

    def problem(kind, text, items=()):
        problems.append({"kind": kind, "text": text, "items": list(items)})

    lowered = str(root.resolve()).lower()
    if any(s in lowered for s in SYNCED):
        problem("synced", "The folder is in a place that syncs to the cloud.")
    elif any(p.lower() in ("documents", "desktop") for p in root.resolve().parts):
        problem("synced", "The folder is inside Documents or Desktop, which often sync to the cloud.")

    missing = [f for f in ["CLAUDE.md"] if not (root / f).is_file()]
    missing += ["Brain/%s" % f for f in FOLDERS if not (brain / f).is_dir()]
    missing += ["Brain/%s/README.md" % f for f in FOLDERS if (brain / f).is_dir() and not (brain / f / "README.md").is_file()]
    missing += [] if (brain / "README.md").is_file() else ["Brain/README.md"]
    missing += [] if list((brain / "_Templates").glob("*.md")) else ["Brain/_Templates"]
    if missing:
        problem("missing", "Files or folders are missing.", missing)

    unfilled = [f for f in ["CLAUDE.md", "Brain/README.md"]
                if (root / f).is_file() and re.search(r"(?<!\[)\[(?:Name\](?!\])|task app\]|List each tag)", read(root / f))]
    if unfilled:
        problem("unfilled", "Files still have blanks that were never filled in.", unfilled)

    absent = [f for f in IDENTITY if not (root / f).is_file() or len(read(root / f).strip()) < 40]
    if absent:
        problem("identity", "The Context Interview isn't finished.", absent)
    elif (root / "CLAUDE.md").is_file() and "Not written yet" in read(root / "CLAUDE.md"):
        problem("identity", "CLAUDE.md still says the identity files aren't written.")
    if (root / "CLAUDE.md").is_file():
        rules = read(root / "CLAUDE.md")
        if "Brain/README.md" not in rules:
            problem("claude-md", "CLAUDE.md doesn't point Claude to the Brain.")
        if "To Do.md" in rules and not (root / "To Do.md").is_file():
            problem("to-do", "The To Do list is missing.")
    if not (root / "Morning brief.md").is_file():
        problem("brief", "There are no morning brief instructions.")
    if not (root / "Evening sweep.md").is_file():
        problem("sweep-file", "There are no evening sweep instructions in the folder.")
    if not (root / "Weekly checkup.md").is_file():
        problem("weekly", "The weekly checkup isn't set up.")
    if not (brain / "Knowledge/My connected apps.md").is_file():
        problem("apps", "There's no list of connected apps.")

    hubs = {p: read(p) for p in notes(brain / "MOCs")}
    have = {t for text in hubs.values() for t in tags(text)}
    readme = read(brain / "README.md") if (brain / "README.md").is_file() else ""
    listed = {plain(t) for t in re.findall(r"^[ \t]*[-*] `([^`\n]+)`:", readme, re.M)}
    valid = have | listed
    if not hubs or listed - have:
        problem("hubs", "A business has no hub.", sorted(listed - have))
    linked = set().union(*(links(text) for text in hubs.values()))
    counts, untagged, wrong, unlinked = {}, [], [], []
    for folder in FOLDERS:
        found = notes(brain / folder)
        counts[folder] = len(found)
        for p in found:
            rel = str(p.relative_to(brain))
            if folder in TAGGED:
                t = tags(read(p))
                if not t:
                    untagged.append(rel)
                elif valid and not set(t) <= valid:
                    wrong.append(rel)
            if folder in HUBBED and plain(p.stem) not in linked:
                unlinked.append(rel)
    facts["notes"] = counts
    if untagged:
        problem("untagged", "Notes have no business tag.", untagged)
    if wrong:
        problem("wrong-tag", "Notes have a tag that isn't one of your businesses.", wrong)
    if unlinked:
        problem("unlinked", "Notes aren't linked from a hub.", unlinked)

    daily, review, checked = {}, [], []
    for p in notes(brain / "Daily"):
        try:
            day = dt.date.fromisoformat(p.stem)
        except ValueError:
            continue
        text = read(p)
        log = sections(text, "Brain sweep").replace(TEMPLATE_LINE, "").strip()
        daily[day] = bool(log)
        if sections(text, "Brain checkup"):
            checked.append(day)
        if waiting(text):
            review.append(p.stem)
    swept = sorted(d for d, ok in daily.items() if ok)
    facts["last_sweep"] = swept[-1].isoformat() if swept else None
    facts["waiting_for_review"] = review[-7:]
    facts["last_checkup"] = max(checked).isoformat() if checked else None
    # Only once the checkup has been set up for two weeks, so a new one isn't blamed.
    weekly = root / "Weekly checkup.md"
    if weekly.is_file() and (today - dt.date.fromtimestamp(weekly.stat().st_mtime)).days > 14 \
            and not any((today - d).days <= 14 for d in checked):
        problem("checkup-missed", "The weekly checkup hasn't run in the last two weeks.")
    if not swept:
        problem("sweep", "The evening sweep has never run.")
    else:
        # Today isn't swept until 11 pm, so it never counts as missed.
        days = [swept[0] + dt.timedelta(days=n) for n in range(1, max((today - swept[0]).days, 1))]
        gaps = [d for d in days if not daily.get(d)]
        recent = [d.isoformat() for d in gaps if (today - d).days <= 7]
        older = [d.isoformat() for d in gaps if 7 < (today - d).days <= 60]
        if recent:
            problem("sweep", "The evening sweep missed days in the last week.", recent)
        if older:
            problem("older-gap", "Older days were never swept. The sweep won't go back for them by itself.", older)
    if unreadable:
        problem("unreadable", "Files couldn't be opened.", unreadable)
    facts["problems"] = problems
    return facts


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    a = ap.parse_args()
    root = Path(a.folder).expanduser()
    if not (root / "Brain").is_dir():
        print("This isn't an AI Brain folder: there's no Brain folder inside it.")
        sys.exit(2)
    facts = inspect(root, a.today)
    if a.json:
        print(json.dumps(facts, indent=2))
    else:
        print("Notes: " + ", ".join("%s %d" % kv for kv in facts["notes"].items()))
        print("Last sweep: %s" % (facts["last_sweep"] or "never"))
        print("Last weekly checkup: %s" % (facts["last_checkup"] or "never"))
        if facts["waiting_for_review"]:
            print("Days with something to review: " + ", ".join(facts["waiting_for_review"]))
        print("Needs attention: %s" % (len(facts["problems"]) or "nothing"))
        for p in facts["problems"]:
            print("- " + p["text"])
            for item in p["items"][:15]:
                print("    " + item)
            if len(p["items"]) > 15:
                print("    and %d more" % (len(p["items"]) - 15))
        print("Not checked here: whether the sweep, brief, and weekly checkup are scheduled, and whether the apps still connect.")
    sys.exit(1 if facts["problems"] else 0)


if __name__ == "__main__":
    main()
