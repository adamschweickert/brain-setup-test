---
name: checkup
description: >-
  Checks the health of the user's AI Brain and fixes what it can: missing files,
  a sweep that stopped running, notes with no tag or no link, and app connections
  that broke. Use when the user runs /brain:checkup, or says "check my Brain,"
  "is my Brain working," "my sweep didn't run," or "my morning brief didn't show
  up." Not for first-time setup (setup).
license: Proprietary. See LICENSE in the plugin folder.
metadata:
  version: "0.3.0"
---

# Brain checkup

`SKILL_DIR` means the folder this SKILL.md is in. The check only reads. Nothing
changes until the user says yes.

**The weekly run:** when the "Brain weekly checkup" scheduled task sends you
here through `Weekly checkup.md`, nobody is watching. Do step 1 only, then
follow `Weekly checkup.md` for the rest. Don't ask and don't fix anything.

**Two habits:** end every message with one clear action or question, and if
they say they're lost, say in one line where they are and the one thing to
do next.

## 1. Look

Run this, then look at the notes it names:

```bash
python3 "SKILL_DIR/scripts/check_brain.py" "THEIR_FOLDER"
```

If Python isn't available (on Windows try `python` and `py -3`), check the same
things by hand.

Then check what the script can't see:

- **Scheduled tasks:** are "Brain daily sweep," "Morning brief," and "Brain
  weekly checkup" all there, turned on, and set to the right times? If you can't see scheduled tasks, ask
  them to look under Scheduled in the left sidebar.
- **The folder's location:** if the path you see isn't a place on their computer,
  ask them where the folder is. The script can't tell if it's synced.
- **Setup:** if `.brain-setup.json` lists open or skipped steps, those are things
  to finish, not things that broke. If there are no People notes, ask
  how the People Interview is going. It may be started with nothing saved yet.
- **Connections:** for each app in `Brain/Knowledge/My connected apps.md`, make
  one small read. Never send or change anything.
- **People the Brain doesn't know:** if email or calendar is connected and
  `Brain/People` has at least 5 notes, find anyone they emailed or met with at
  least 3 times in the last 30 days, from a work account, who has no note in
  `Brain/People`. Skip newsletters, automated mail, mass emails, and anyone who
  looks like a doctor, lawyer, financial adviser, or other private matter. Name
  at most 5, the most frequent first.
- **Apps they use but haven't connected:** if their email or calendar shows a
  tool they clearly use every week (for example, Zoom meetings but no meeting
  recorder), mention it once and point them to `/brain:add-app`.

## 2. Report

Keep it short and plain, in this order:

1. One line: is the Brain healthy, or does it need attention? Add the plugin
   version from this skill's header.
2. **Working:** a few words each.
3. **Needs attention:** what's wrong, what it means for them, and the fix.
   Worst first.

Only report what you checked. If you couldn't check something, say so.

## 3. Fix

Ask which ones to fix, then do them:

| Problem | Fix |
|---|---|
| A file is missing | Run `/brain:setup`. It only adds what's missing. |
| `user.md`, `soul.md`, or `identity.md` is missing | `/brain:context-interview` in a new chat |
| Sweep missed days | Sweep those days now, oldest first, up to the last 7. Then find out why: computer asleep, Claude closed, or stuck waiting on a permission. |
| A scheduled task is gone | Run `/brain:setup` and say "set up my daily runs again" (step 7) |
| The weekly checkup or `Evening sweep.md` is missing | Run `/brain:setup` and say "add the weekly checkup." It adds only what's missing and keeps the tasks they have |
| People they deal with a lot have no note | Make a People note for each one they say yes to, from the template, tagged and linked from the hub |
| A new app should be read by the sweep | `/brain:add-app` |
| Older days were never swept | Ask if they want them swept now, oldest first. Skipping them is fine. |
| A business has no hub | Make the hub again from the tag in `Brain/README.md`. Don't change tags on notes. |
| `CLAUDE.md` doesn't point to the Brain | Offer to add the lines from `SKILL_DIR/../setup/templates/CLAUDE.md` below theirs |
| A file couldn't be opened | Show them which, and ask before touching it |
| A connection stopped working | They sign in again under Plugins, Connectors. Then test it. |
| A note has no tag, a wrong tag, or no link from a hub | Show your pick for each and get one yes for the batch |
| The folder is in a synced place | Explain the risk and help them move it. Don't move it without a yes. |

Never delete a note. Run the script again afterward and say what's still open.
