---
name: today
description: >-
  Your day, ready right now: your meetings, the emails that need you, and what to start
  on.
  Runs TODAY right now, at any hour, without waiting for its schedule: shows the user
  their meetings, the emails that need them, and what to start on, then works through
  it with them. Use when the user runs /ai-brain:today, or says "run TODAY" or "good
  morning" with their AI Brain folder connected. Not for a plain question about the
  date or one meeting, or for fixing TODAY when it didn't show up (checkup).
license: Proprietary. See LICENSE in the plugin folder.
metadata:
  version: "0.4.25"
---

# Run TODAY now

1. **Find their AI Brain folder** among the folders connected to this chat. It has
   `CLAUDE.md` and `Brain/README.md` in it. If you can't see it, say "I can't see your
   AI Brain in this chat yet," and give these clicks:
   1. Look at the box where you type, down below in Claude. Click the **+** in it.
   2. Click **Add folder**.
   3. Find **AI Brain** in your home folder and click it once.
   4. Click **Open**.
   5. Type **done** and press Enter.

   Never make a new folder.
2. **Open `Today.md`** at the top of that folder and follow it from start to finish. If it
   isn't there, their setup isn't finished: tell them to type
   `/ai-brain:ai-brain-setup` and say "continue my setup."
3. This is a working session, so stay with them and work through the list. If TODAY
   already ran today, show only what's left. The scheduled one still runs on its own the
   next workday.

Always say "AI Brain," never just "Brain." Write LEARN, TODAY, and OPTIMIZE in capital
letters. Never use an em dash. Never talk about files or tools; say what you did for
them.
