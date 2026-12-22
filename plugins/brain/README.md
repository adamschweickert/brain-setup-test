# AI Brain Setup

By [BuildTheProcess](https://buildtheprocess.io)

Your AI Brain is a folder of plain notes on your own computer. Claude reads it
before it helps you, so it knows who you are, who you work with, and what you've
already decided. This plugin builds it with you and keeps an eye on it.

## Install it

1. Open Claude on your computer. You need a paid plan.
2. Open **Customize**, then **Plugins**.
3. Click **Add**, then **Upload plugin**, and choose the file you were sent.
   Don't unzip it first.

No upload option? Your company's Claude admin may have turned it off. Ask them
to open **Organization settings**, **Plugins & skills**, **Policy**, and turn on
**User-created skills**.

## Use it

Start a new chat on your **AI Brain** folder and type one of these:

| Type this | What happens |
|---|---|
| `/brain:setup` | Builds your Brain with you in 10 steps, about an hour. Stop any time; it picks up where you left off. Say "I'm lost" any time to get back on track. |
| `/brain:context-interview` | A 10 to 15 minute interview that fills the gaps in what Claude knows about you. Use a new chat. |
| `/brain:people-interview` | Claude takes you through the people in your life, one at a time, and writes a note for each one. Use a new chat and pin it. |
| `/brain:checkup` | Checks that everything is working and fixes what it can. |
| `/brain:add-app` | Adds an app you start using later, such as a meeting recorder, and makes sure your evening sweep reads it. |

## What you end up with

- **Your Brain:** eight folders for people, projects, decisions, companies,
  meetings, daily notes, knowledge, and a hub for each business.
- **An evening sweep:** every night at 11, Claude files what happened that day.
- **A morning brief:** every workday, your meetings, the emails that need you,
  and the three things to start on. Then Claude works through them with you.
  If something stopped working, the brief opens with one line saying so.
- **A weekly checkup:** every Friday afternoon, Claude checks that your Brain is
  healthy and notes anything that needs you. Monday's brief asks about it.

Your computer has to be awake with Claude open for the sweep, the brief, and the
checkup. If
the sweep misses a night, it catches up the next time Claude opens, for up to 7
days.

## Your information

- The weekly checkup reads your last 30 days of work email and meetings to find
  people your Brain doesn't know yet. It skips private matters and asks before
  adding anyone.
- Your notes are ordinary files in a folder on your computer. You own them, and
  you can open them without Claude.
- This plugin sends nothing to BuildTheProcess. It has no tracking.
- Claude reads your notes and your connected apps to do its work, so Anthropic
  handles that information under your Claude plan's terms.
- If you have more than one account on the same app, we connect them through
  Composio, a separate company with its own terms. You're asked first.
- The setup never sends, deletes, or changes anything in your email, calendar,
  or chat. Your Brain's rules tell Claude to ask you first every time.
- The evening sweep adds follow-ups to your task app only if you say yes to that
  during setup.
- Claude is told never to save passwords, account numbers, or sign-in codes.
  Please don't put them in your Brain yourself.

## If something seems off

Type `/brain:checkup` first. It finds most problems and tells you the fix. Still
stuck? Email adam@buildtheprocess.io.

## The fine print

Copyright 2026 BuildTheProcess, LLC. All rights reserved. See [LICENSE](LICENSE).
What changed in each version is in [CHANGELOG.md](CHANGELOG.md). Claude is made
by Anthropic, and Obsidian is made by its own company. BuildTheProcess isn't
part of either one.
