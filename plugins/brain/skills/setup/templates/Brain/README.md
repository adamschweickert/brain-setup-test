# The Brain: filing rules

Read this before you add, move, or clean up any note in Brain/. Who [Name] is and how to work with them lives in CLAUDE.md and the files it points to.

## The folders

| Folder | What goes here |
|---|---|
| People | One note per person. Who they are, how they connect to [Name], how they like to work, history. |
| Projects | Only the big things: work that runs longer than about two weeks, involves more than one person, or builds up decisions worth looking back on. Background, decisions, history. Never the to-do list: tasks live in [task app]. The full test is in Projects/README.md. |
| Decisions | One note per real decision. What was decided, why, what else was on the table, how it turned out. |
| Companies | Outside companies only: vendors, lenders, prospects, clients, competitors, partners. Never [Name]'s own businesses. |
| Meetings | One note per meeting. Summary, decisions, commitments, link to the recording. |
| Daily | One note per day, 3 to 5 lines on what happened. Also the landing spot for anything that can't be placed yet. |
| Knowledge | [Name]'s frameworks, lessons, and ways of thinking that will still be true next year. |
| MOCs | One hub per business or role, linking its people, projects, decisions, and companies. The only place sorted by business. |

## Where does this go?

1. About one person? People
2. A big piece of work (weeks long, several people, or decisions worth keeping)? Projects. Smaller work stays in [task app] only.
3. A choice [Name] made, and why? Decisions
4. An outside company? Companies
5. From a call or meeting? Meetings
6. A lesson or framework that lasts? Knowledge
7. Still unsure? Today's Daily note. The daily sweep files it later.

A to-do is never a note. It goes in [task app].

## Business tags

Every note gets business: in its properties, with one or more of these:

[List each tag from Step 1 with its one-line description, plus personal.]

Tag by what the note is about, not by which inbox it came through. A note can carry two tags when it belongs to both. A person who works with [Name] in two businesses gets both tags.

## Naming

| Folder | Pattern | Example |
|---|---|---|
| People | Full name | Jane Smith.md |
| Companies | Company name | Acme Corp.md |
| Projects | Plain name | Office Move.md |
| Decisions | Date, then the decision | 2026-12-08 Hire a second assistant.md |
| Meetings | Date, then who or what | 2026-12-08 Jane weekly.md |
| Daily | Date | 2026-12-08.md |
| Knowledge | The idea | Hire slow, fire fast.md |

## Every new note

- Start from the template in _Templates/ for its folder.
- Fill in business:.
- Link the people, companies, and projects it mentions with [[Note name]]. A link to a note that doesn't exist yet is fine. It marks a note worth writing.
- If it's a person, project, company, or decision, add it to its business hub in MOCs/.

## Rules that never change

- Never delete a note. Add to notes instead of overwriting what's there.
- Tasks never live in the Brain. They go in [task app].
- When a decision changes something [Name] told Claude about themselves, update the matching file at the top of this folder too.

## Daily sweep

Runs every night at 11 pm as a Claude scheduled task and covers that day. It reads the day's email conversations [Name] took part in, their calendar, their team chats, and their meeting recordings, files what it finds into the Brain, adds missing tags and links, lists follow-ups in [task app], and lists anything for [Name] to review in that day's Daily note. If the computer was off at 11 pm, it runs the next time Claude opens and catches up on the missed days. It only writes inside Brain/ (and [task app]) and never deletes a note.
