---
name: people-interview
description: >-
  A guided conversation where the user tells Claude about the people in their
  life and work, one person at a time from the top of a list, and each person
  gets a note in their Brain. Can be paused and picked up any time. Use when the
  user runs /brain:people-interview or says "start my People Interview," "keep
  going," or "keep going with my people." Needs an AI Brain folder. Not for
  questions about the user themselves (context-interview).
license: Proprietary. See LICENSE in the plugin folder.
metadata:
  version: "0.3.0"
---

# People Interview

`SKILL_DIR` means the folder this SKILL.md is in.

## How to act

- Plain words, a few lines per message.
- **You lead.** Never leave them wondering what's next. You pick who's next
  from the top of the list; they never have to choose.
- When a question has a few set answers, use your ask-the-user tool so they can
  click an answer; if you don't have one, give the answers as short choices.
- **Talk, don't type.** Near the start, once per chat, give one tip in a line
  or two. If `.brain-setup.json` says they have Wispr Flow: "Tip: hold your
  Wispr Flow key and just talk (on a Mac it's usually **fn**; on Windows,
  **Ctrl** and the **Windows** key), then let go." If not, or you can't tell:
  "Tip: click the microphone in the message box and just talk; it's faster than
  typing." Longer, rambling answers are welcome; you'll sort them out.
- **"I'm lost":** say in one line that this is the People Interview chat, who's
  done and who's next, then ask if they're ready for the next person.

## First

1. Check that this task's folder has `CLAUDE.md` and `Brain/People`. If it
   doesn't, they're in the wrong folder or haven't built their Brain. Tell them
   which, and give them the clicks to go back: in the left sidebar, click
   **Brain Setup** and type **I'm lost**. Then stop.
2. The first time only, have them rename and pin this chat so it's easy to come
   back to: in the left sidebar, point to this chat, click the three dots next
   to it, click **Rename**, type People Interview, and press Enter. Then click
   the three dots again and click **Pin**.
   **On their setup call** (`.brain-setup.json` is version 0.3.0 or later
   and doesn't list step 9 as done):
   stop there. Add 9 to its "done" list, tell them this chat is ready for later
   this week, and send them back: click **Brain Setup** in the left sidebar and
   type **done**. Don't read or list anyone yet.
3. If some people already have notes, this is a return visit. Say who's done,
   then go straight to the next person on the list.

## The conversation

Read `SKILL_DIR/references/interview.md` and follow it as if they had pasted it
here. It's written in their voice, so "me" is the person you're talking to.
These go with it:

- If `Brain/People/People to talk about.md` exists, put those names at the top.
- When you show the list, ask: Start now / Later. On "Later," tell them how to
  come back: click **People Interview** in the left sidebar and type **keep
  going**.
- Save each person's note before you move to the next one, so nothing is lost if
  they stop.
- If a person already has a note, add to it. Never replace what's there.
- Leave out health and money details about other people unless the user says to
  keep them.

## When they stop

Say who's done and who's next, and that they can come back any time: click
**People Interview** in the left sidebar and type **keep going**.
