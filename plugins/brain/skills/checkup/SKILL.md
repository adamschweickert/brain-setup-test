---
name: checkup
description: >-
  Checks the health of the user's AI Brain and fixes what it can: missing files,
  Learn, Today, or Optimize not running, notes with no tag or no link, files from
  an older version, and app connections that broke. Use when the user runs
  /brain:checkup, or says "check my AI Brain," "is my AI Brain working," "Learn
  didn't run," or "Today didn't show up." Not for first-time setup (setup).
license: Proprietary. See LICENSE in the plugin folder.
metadata:
  version: "0.4.7"
---

# AI Brain checkup

`SKILL_DIR` means the folder this SKILL.md is in. The check only reads. Nothing
changes until the user says yes.

**From Optimize:** when the "Optimize" scheduled task sends you here through
`Optimize.md`, nobody is watching. Do step 1 only, then go back to `Optimize.md`
for the rest. Don't ask anything.

**Three habits:** end every message with one clear action or question. If they
say they're lost, say in one line where they are and the one thing to do next.
Always say "AI Brain," never just "Brain."

## 1. Look

Run this, then look at the notes it names:

```bash
python3 "SKILL_DIR/scripts/check_brain.py" "THEIR_FOLDER"
```

If Python isn't available (on Windows try `python` and `py -3`), check the same
things by hand.

Then check what the script can't see:

- **Scheduled tasks:** are "Learn," "Today," and "Optimize" all there, turned on, and set to the right times? If you can't see scheduled tasks, ask
  them to look under Scheduled in the left sidebar.
- **The folder's location:** if the path you see isn't a place on their computer,
  ask them where the folder is. The script can't tell if it's synced.
- **Setup:** if `.brain-setup.json` lists open or skipped steps, those are things
  to finish, not things that broke. If there are no People notes, the People
  Interview hasn't happened yet. It's planned for their next session.
- **Version:** if "version" in `.brain-setup.json` is older than the version in
  this skill's header, their files are from an older version. The fix is to
  update them. `SKILL_DIR/../../CHANGELOG.md` says what's new.
- **Connections:** for each app in `Brain/Knowledge/My connected apps.md`, make
  one small read. Never send or change anything.
- **People the AI Brain doesn't know:** if email or calendar is connected and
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

1. One line: is the AI Brain healthy, or does it need attention? Add the plugin
   version from this skill's header.
2. **Working:** a few words each.
3. **Needs attention:** what's wrong, what it means for them, and the fix.
   Worst first.

Only report what you checked. If you couldn't check something, say so.

## 3. Fix

Ask which ones to fix, then do them. When a fix needs another command, give the
clicks in full, every time. First say: "A new chat can't see your AI Brain until
you connect the folder to it."

1. Look at the top of the list on the left side of Claude. Click **New chat**. An
   empty chat opens.
2. Look at the box where you type. If you see the words **AI Brain** by it, your
   folder is already connected, so go to number 6. If you don't, click the **+**
   by the box. A small menu pops up.
3. Click **Add folder**. A window opens that shows the folders on your computer.
4. Find the folder named **AI Brain**. It's in your home folder, next to Desktop
   and Downloads. Click it once, then click **Open**.
5. Look by the box where you type again. You should now see the words **AI
   Brain**. That means this chat can use your AI Brain.
6. Click in the box, type **the command**, and press Enter.

| Problem | Fix |
|---|---|
| A file is missing | Run `/brain:setup`. It only adds what's missing. |
| `user.md`, `soul.md`, or `identity.md` is missing | `/brain:context-interview` in a new chat |
| Learn missed days | Follow `Learn.md` for those days now, oldest first, up to the last 7. Then find out why: computer asleep, Claude closed, or stuck waiting on a permission. |
| A scheduled task is gone | Run `/brain:setup` and say "schedule Learn, Today, and Optimize again" |
| Files are from an older version, or `Learn.md`, `Today.md`, or `Optimize.md` is missing | Run `/brain:setup` and say "update my AI Brain files." It keeps a copy of the old ones |
| To Do.md still has open items, but they use a task app | "Moving to a task app" in `/brain:add-app` |
| People they deal with a lot have no note | Make a People note for each one they say yes to, from the template, tagged and linked from the hub |
| Learn should read a new app | `/brain:add-app` |
| Learn never covered some older days | Ask if they want those done now, oldest first. Skipping them is fine. |
| A business has no hub | Make the hub again from the tag in `Brain/README.md`. Don't change tags on notes. |
| `CLAUDE.md` doesn't point to the AI Brain | Offer to add the lines from `SKILL_DIR/../setup/templates/CLAUDE.md` below theirs |
| A file couldn't be opened | Show them which, and ask before touching it |
| A connection stopped working | They sign in again under Plugins, Connectors. Then test it. |
| A note has no tag, a wrong tag, or no link from a hub | Show your pick for each and get one yes for the batch |
| The folder is in a synced place | Explain the risk and help them move it. Don't move it without a yes. |

Never delete a note. Run the script again afterward and say what's still open.
