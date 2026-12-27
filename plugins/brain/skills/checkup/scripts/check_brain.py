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

FOLDERS = ["People", "Projects", "Decisions", "Companies", "Meetings", "Daily", "Knowledge", "MOCs", "Inbox"]
TAGGED = ["People", "Projects", "Decisions", "Companies", "Meetings", "Knowledge"]
HUBBED = ["People", "Projects", "Decisions", "Companies"]
IDENTITY = ["user.md", "soul.md", "identity.md"]
TEMPLATE_LINES = ("Learn writes what it filed here.", "The daily sweep logs what it filed here.")
# Before 0.4.0, Learn was the evening sweep, Today the morning brief, and Optimize the weekly checkup.
LEARN = r"(?:Learn|Brain sweep)"
OPTIMIZE = r"(?:Optimize|Brain checkup)"
OLD_NAMES = {"Learn.md": "Evening sweep.md", "Today.md": "Morning brief.md", "Optimize.md": "Weekly checkup.md"}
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

    unfilled = [f for f in ["CLAUDE.md", "Brain/README.md", *OLD_NAMES]
                if (root / f).is_file() and re.search(r"(?<!\[)\[(?:Name\](?!\])|my name\]|task app\]|List each tag)", read(root / f))]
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
            problem("claude-md", "CLAUDE.md doesn't point Claude to the AI Brain.")
        listed_here = (root / "To Do.md").is_file()
        if "To Do.md" in rules and not listed_here:
            problem("to-do", "The To Do list is missing.")
        elif listed_here and "Brain/README.md" in rules and "To Do.md" not in rules \
                and re.search(r"^[ \t]*[-*] \[ \] ", read(root / "To Do.md"), re.M):
            problem("two-lists", "To Do.md still has open items, but the to-do list lives in a task app.")
    old = [o for new, o in OLD_NAMES.items() if (root / o).is_file() and not (root / new).is_file()]
    if old:
        problem("old-files", "These files are from an older version and need updating.", old)
    for new, kind, text in (("Today.md", "today", "Today isn't set up."), ("Learn.md", "learn-file", "Learn isn't set up."),
                            ("Optimize.md", "optimize", "Optimize isn't set up.")):
        if not (root / new).is_file() and OLD_NAMES[new] not in old:
            problem(kind, text)
    stale = [str(p.relative_to(root)) for p in [brain / "_Templates/Daily.md", brain / "Daily/README.md"]
             if p.is_file() and re.search(r"brain sweep|daily sweep", read(p), re.I)]
    if stale and not old:
        problem("old-files", "These files are from an older version and need updating.", stale)
    if (root / "CLAUDE.md").is_file() and "To Do.md" not in read(root / "CLAUDE.md"):
        left = [p for p in [root / "Learn.md", root / "Today.md", *sorted(brain.glob("*/README.md")), *sorted((brain / "_Templates").glob("*.md")), *notes(brain / "Projects")]
                if p.is_file() and "To Do.md" in read(p)]
        if left:
            problem("to-do-leftovers", "These files still point to To Do.md, but the to-do list lives in a task app.", [str(p.relative_to(root)) for p in left])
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
        log = sections(text, LEARN)
        for line in TEMPLATE_LINES:
            log = log.replace(line, "")
        daily[day] = bool(log.strip())
        if sections(text, OPTIMIZE):
            checked.append(day)
        if waiting(text):
            review.append(p.stem)
    swept = sorted(d for d, ok in daily.items() if ok)
    facts["last_sweep"] = swept[-1].isoformat() if swept else None
    facts["waiting_for_review"] = review[-7:]
    facts["last_checkup"] = max(checked).isoformat() if checked else None
    # Only once Optimize has been set up for two weeks, so a new one isn't blamed.
    weekly = next((root / n for n in ("Optimize.md", "Weekly checkup.md") if (root / n).is_file()), None)
    if weekly and (today - dt.date.fromtimestamp(weekly.stat().st_mtime)).days > 14 \
            and not any((today - d).days <= 14 for d in checked):
        problem("checkup-missed", "Optimize hasn't run in the last two weeks.")
    if not swept:
        problem("sweep", "Learn has never run.")
    else:
        # Learn doesn't cover today until 11 pm, so it never counts as missed.
        days = [swept[0] + dt.timedelta(days=n) for n in range(1, max((today - swept[0]).days, 1))]
        gaps = [d for d in days if not daily.get(d)]
        recent = [d.isoformat() for d in gaps if (today - d).days <= 7]
        older = [d.isoformat() for d in gaps if 7 < (today - d).days <= 60]
        if recent:
            problem("sweep", "Learn missed days in the last week.", recent)
        if older:
            problem("older-gap", "Learn never covered some older days, and it won't go back for them by itself.", older)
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
        print("Learn last ran: %s" % (facts["last_sweep"] or "never"))
        print("Optimize last ran: %s" % (facts["last_checkup"] or "never"))
        if facts["waiting_for_review"]:
            print("Days with something to review: " + ", ".join(facts["waiting_for_review"]))
        print("Needs attention: %s" % (len(facts["problems"]) or "nothing"))
        for p in facts["problems"]:
            print("- " + p["text"])
            for item in p["items"][:15]:
                print("    " + item)
            if len(p["items"]) > 15:
                print("    and %d more" % (len(p["items"]) - 15))
        print("Not checked here: whether Learn, Today, and Optimize are scheduled, and whether the apps still connect.")
    sys.exit(1 if facts["problems"] else 0)


if __name__ == "__main__":
    main()
