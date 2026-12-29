#!/usr/bin/env python3
"""Create the AI Brain folders and files from the templates next to this script.

Never overwrites or deletes a file that is already there. Standard library only.

  python3 build_brain.py --dest FOLDER --name Dana \
      --business "acme|Acme Co|My roofing company" --business "board|Library Board|Board seat" \
      [--task-app Todoist]
  python3 build_brain.py --dest FOLDER --name Dana [--task-app Todoist] --runs
      writes Learn.md, Today.md, and Optimize.md
  python3 build_brain.py --dest FOLDER --check
"""
import argparse
import json
import re
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"
REFERENCES = TEMPLATES.parent / "references"
FOLDERS = ["People", "Projects", "Decisions", "Companies", "Meetings", "Daily", "Knowledge", "MOCs", "Inbox", "_Templates"]
TAG_SLOT = "[List each tag from Step 1 with its one-line description, plus personal.]"
PERSONAL = ("personal", "Personal", "family, friends, faith, health, home, and money")


def parse_business(raw):
    parts = [p.strip() for p in raw.split("|")]
    if len(parts) != 3 or not all(parts):
        sys.exit('Each --business needs three parts: "tag|Business name|one-line description". Got: ' + raw)
    tag = re.sub(r"[^a-z0-9]+", "-", parts[0].lower()).strip("-")
    title = re.sub(r'[\\/:*?"<>|#^\[\]]+', " ", parts[1])
    title = re.sub(r"\s+", " ", title).strip(" .")
    if not tag or not title:
        sys.exit("That tag or business name has no usable letters in it: " + raw)
    return tag, title, parts[2]


def expected(dest):
    files = []
    for src in sorted(TEMPLATES.rglob("*")):
        if src.is_file() and src.name != "_hub.md":
            rel = src.relative_to(TEMPLATES)
            parts = [".obsidian" if p == "dot-obsidian" else p for p in rel.parts]
            files.append((src, dest.joinpath(*parts)))
    return files


def check(dest):
    missing = [str(t.relative_to(dest)) for _, t in expected(dest) if not t.exists()]
    missing += ["Brain/%s/" % f for f in FOLDERS if not (dest / "Brain" / f).is_dir()]
    hubs = sorted(p.name for p in (dest / "Brain" / "MOCs").glob("*.md") if p.name != "README.md")
    readme = dest / "Brain" / "README.md"
    listed = set(re.findall(r"^[ \t]*[-*] `([^`\n]+)`:", readme.read_text(encoding="utf-8", errors="replace"), re.M)) if readme.is_file() else set()
    have = set()
    for h in hubs:
        text = (dest / "Brain" / "MOCs" / h).read_text(encoding="utf-8", errors="replace")
        have.update(re.findall(r"[\w-]+", " ".join(re.findall(r"^business:(.*)$", text, re.M))))
    missing += ["a hub for the tag " + t for t in sorted(listed - have)]
    rules = dest / "CLAUDE.md"
    if rules.is_file() and "Brain/README.md" not in rules.read_text(encoding="utf-8", errors="replace"):
        missing.append("our lines in their own CLAUDE.md")
    print("Hubs: " + (", ".join(hubs) if hubs else "none"))
    print("Missing: " + (", ".join(missing) if missing else "nothing"))
    return 1 if missing or not hubs else 0


def merge_json(target, ours):
    """Add only the Obsidian settings that aren't there. Never change one the client already has."""
    try:
        theirs = json.loads(target.read_text(encoding="utf-8"))
    except ValueError:
        return "left alone (could not read it)"
    if not isinstance(theirs, dict):
        return "left alone (older Obsidian format)"
    if target.name == "graph.json" and not theirs.get("colorGroups"):
        theirs.pop("colorGroups", None)  # an empty list just means they never picked colors

    differ = ["%s is %s, setup uses %s" % (k, json.dumps(theirs[k]), json.dumps(v))
              for k, v in ours.items() if k in theirs and theirs[k] != v]
    if target.name == "workspace.json":
        return "their own layout, left alone" if differ else "already set"
    new = {k: v for k, v in ours.items() if k not in theirs}
    if new:
        theirs.update(new)
        target.write_text(json.dumps(theirs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    done = "missing settings added" if new else "already set"
    return done + ("; their choice kept: " + "; ".join(differ) if differ else "")


def runs(dest, name, task_app):
    """The three files the scheduled tasks follow, with the blanks filled in."""
    both = (REFERENCES / "learn-and-today.md").read_text(encoding="utf-8")
    texts = {n: re.search(r"^=== START OF %s ===\n(.*?)^=== END OF" % re.escape(n), both, re.S | re.M).group(1)
             for n in ("Learn.md", "Today.md")}
    texts["Optimize.md"] = (REFERENCES / "optimize.md").read_text(encoding="utf-8")
    values = {"[my name]": name, "[task app]": task_app}
    for n, text in texts.items():
        if (dest / n).exists():
            print("%s (already there, not replaced)" % n)
            continue
        text = re.sub(r"\[my\s+name\]|\[task app\]", lambda m: values[re.sub(r"\s+", " ", m.group(0))], text)
        (dest / n).write_text(text.rstrip("\n") + "\n", encoding="utf-8")
        print("Created " + n)


def first_fill(dest):
    """Leave a one-time job for LEARN's first run. LEARN renames it when it's done."""
    waiting, done = dest / ".first-fill.md", dest / ".first-fill-done.md"
    if waiting.exists() or done.exists():
        print("First fill was already set up")
        return
    src = TEMPLATES.parent / "references" / "first-fill.md"
    waiting.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
    print("Created .first-fill.md")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dest", required=True)
    ap.add_argument("--name")
    ap.add_argument("--task-app", default="")
    ap.add_argument("--business", action="append", default=[])
    ap.add_argument("--runs", action="store_true")
    ap.add_argument("--first-fill", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    dest = Path(a.dest).expanduser()
    if not dest.is_dir():
        sys.exit("That folder doesn't exist: %s" % dest)
    if a.check:
        sys.exit(check(dest))
    if a.runs:
        if not (a.name or "").strip():
            sys.exit("Need --name.")
        runs(dest, a.name.strip(), a.task_app.strip() or "To Do.md")
        if a.first_fill:
            first_fill(dest)
        sys.exit(0)
    if not (a.name or "").strip() or not a.business:
        sys.exit("Need --name and at least one --business.")

    hubs = []
    for tag, title, desc in [parse_business(b) for b in a.business] + [PERSONAL]:
        if tag in [h[0] for h in hubs]:
            if tag == "personal":
                continue
            sys.exit("Two businesses have the same tag: " + tag)
        if title.lower() in [h[1].lower() for h in hubs]:
            sys.exit("Two businesses have the same name: " + title)
        hubs.append((tag, title, desc))

    task_app = a.task_app.strip() or "To Do.md"
    tag_list = "\n".join("- `%s`: %s" % (t, d) for t, _, d in hubs)

    def fill(text):
        # One pass, so an answer that happens to contain "[Name]" is never filled twice.
        values = {"[Name]": a.name.strip(), "[task app]": task_app, TAG_SLOT: tag_list}
        # [[double brackets]] are links between notes, never blanks to fill.
        pattern = r"(?<!\[)(?:%s)(?!\])" % "|".join(re.escape(k) for k in values)
        return re.sub(pattern, lambda m: values[m.group(0)], text)

    created, kept = [], []

    def write(target, text):
        rel = str(target.relative_to(dest))
        if target.exists():
            kept.append(rel + " (already there)")
            return
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        created.append(rel)

    for folder in FOLDERS:
        (dest / "Brain" / folder).mkdir(parents=True, exist_ok=True)
    for src, target in expected(dest):
        text = src.read_text(encoding="utf-8")
        if target.suffix == ".json":
            if target.exists():
                kept.append("%s (%s)" % (target.relative_to(dest), merge_json(target, json.loads(text))))
            else:
                write(target, text)
        else:
            write(target, fill(text))
    hub = (TEMPLATES / "_hub.md").read_text(encoding="utf-8")
    for tag, title, _ in hubs:
        values = {"[tag]": tag, "[Business name]": title}
        write(dest / "Brain" / "MOCs" / (title + ".md"),
              re.sub(r"\[tag\]|\[Business name\]", lambda m: values[m.group(0)], hub))
    if not a.task_app.strip():
        write(dest / "To Do.md", "# To Do\n\n## Open\n\n## Done\n")

    print("Created %d files:" % len(created))
    for c in created:
        print("  " + c)
    if kept:
        print("Not replaced:")
        for k in kept:
            print("  " + k)
    sys.exit(check(dest))


if __name__ == "__main__":
    main()
