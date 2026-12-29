---
name: people-interview
description: >-
  Claude drafts a note on the people you deal with most, and you say what is right.
  Claude drafts a note on each of the 15 people the user deals with most, from
  their own email and calendar, and the user confirms or fixes each one. Setup
  opens this chat, and the interview is homework for that week. Can be paused and picked up any time. Use when the
  user runs /ai-brain:people-interview or says "start my People Interview," "keep
  going," or "keep going with my people." Needs an AI Brain folder. Not for
  questions about the user themselves (context-interview).
license: Proprietary. See LICENSE in the plugin folder.
metadata:
  version: "1.0.1"
---

# People Interview

`SKILL_DIR` means the folder this SKILL.md is in.

## How to act

- **Never show a question by itself.** First say in a line or two what it's about
  and why you're asking. Keep the question to one short line.
- **Never use an em dash.** Use a period or a comma.
- Plain words, a few lines per message.
- **You lead.** Never leave them wondering what's next. You pick who's next
  from the top of the list; they never have to choose.
- When a question has a few set answers, use your ask-the-user tool so they can
  click an answer; if you don't have one, give the answers as short choices.
- **Talk, don't type.** Near the start, once per chat, give one tip in a line
  or two. If `.brain-setup.json` says "voice" is "shortcut": "Tip: hold down
  **Command** and press **D**, and just talk. Press them again when you're done."
  (On Windows it's **Ctrl** and **D**.) If not, or you can't tell: "Tip:
  click the **microphone** in the box where you type, down below in Claude, and just talk; it's faster than
  typing." Longer, rambling answers are welcome; you'll sort them out.
- **"I'm stuck":** ask for a screenshot, and say how. On a Mac: press Command,
  Shift, 4, drag a box around the screen, then drag the picture into this chat.
  On Windows: press the Windows key, Shift, S, drag a box, then click in this
  chat and press Control, V. Guide them from what it shows.
- **Say "AI Brain,"** never just "Brain."
- **"I'm lost":** say in one line that this is the People Interview chat, who's
  done and who's next, then ask if they're ready for the next person.

## First

1. Check that a folder connected to this chat has `CLAUDE.md` and `Brain/People`.
   If not, the folder probably isn't connected yet. Fix it **in this chat**. Say:
   "This chat can't see your AI Brain yet. Let's connect it." Then:

   1. Look at the box where you type, down below in Claude. Click the **+** by it. A small menu pops up.
   2. Click **Add folder**. A window opens that shows the folders on your
      computer.
   3. Find the folder named **AI Brain**. It's in your home folder, next to
      Desktop and Downloads. Click it once, then click **Open**.
   4. Look inside that box down below, where you type. You should now see a small gray card
      that says **AI Brain**. It's not connected yet. You have to send it.
   5. Click in the box, type **done**, and press **Enter**. That
      sends the folder to this chat.

   Don't show buttons with this message, or the folder never gets sent. Add: "Can't
   find something? Type **stuck**." Then check again. If the folder is connected but those
   files aren't in it, their AI Brain isn't built yet: in the list on the left,
   click **AI Brain Setup**, type **I'm lost**, and press Enter. Then stop.
2. **The first time only, name the chat first, in its own message, before anything
   else.** Bold line: **First, name this chat.** Say: "That way you can always find it
   again."

   1. In the list on the left, point to this chat. It's the one at the top of your
      chats. Click the **three dots**.
   2. Click **Rename**, type **People Interview**, and press **Enter**.
   3. Click the **three dots** again, then click **Pin**.

   Don't show buttons with this one. Then, in the same message: "I'm putting together
   your list of people now. If you're in the middle of your setup, click **AI Brain
   Setup** in the list on the left to go back." Then go right on and make the list,
   without waiting for an answer.
3. If some people already have notes, this is a return visit. Say who's done,
   then go straight to the next person on the list.

## The conversation

Read `SKILL_DIR/references/interview.md` and follow it as if they had pasted it
here. It's written in their voice, so "me" is the person you're talking to.
These go with it:

- If `Brain/People/People to talk about.md` exists, put those names at the top.
- After each draft, let them click: That's right / Fix something / Skip. Say once,
  with the first person, that they can also just talk and add anything they want.
- Never look a person up on the web. Use only their own apps and what they tell you.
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
