# The AI Brain: filing rules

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
| Inbox | Short handoff notes from chats. LEARN files them each night, then moves them to Inbox/Filed. |
| MOCs | One hub per business or role, linking its people, projects, decisions, and companies. The only place sorted by business. |

## Where does this go?

1. About one person? People
2. A big piece of work (weeks long, several people, or decisions worth keeping)? Projects. Smaller work stays in [task app] only.
3. A choice [Name] made, and why? Decisions
4. An outside company? Companies
5. From a call or meeting? Meetings
6. A lesson or framework that lasts? Knowledge
7. Still unsure? Today's Daily note. LEARN files it later.

A to-do is never a note. It goes in [task app]. See "The to-do list" below.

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

## The to-do list

There is one list: [task app]. Every chat, LEARN, and TODAY use it.

[Name] should be able to read a to-do weeks later and know what it's about without opening anything else. Each one has two lines. The first starts with a link to its business hub in Brain/MOCs, then what to do, when it's due, a link to the person, company, or project note, and where it came from. The second is the background, in one or two short sentences: why it matters, who's waiting, and what happens next. In To Do.md it looks like this:

```
- [ ] **[[Riverside Properties]]:** Send Jane the Q1 budget · due Fri Jan 9 · [[Acme Corp]] · from email, Dec 22
  - Why: Jane presents it to her board on Monday. She has last year's numbers and needs ours.
```

Use the hub's exact file name, so the link works. If it isn't about a business, use `[[Personal]]`. Write only background you know. If you don't know why, leave out the second line; never guess.

- **Look first.** Never add one that's already there.
- **Done:** check it off and add the date. In To Do.md, move it under Done.
- **Moved forward, not done:** add one short dated note: what happened and what's next. In To Do.md, it's an indented line under the to-do: "  - Dec 28: sent Jane the draft, waiting on her numbers." In a task app, it's a comment.
- **Changed:** edit the line and add a short dated note, such as (moved to Mon, Dec 23).
- **Dropped:** move it under Done, marked dropped, with the date.
- **Never delete one.**

In a task app, do the same thing its own way: start the description with the business, then the background, the link, and where it came from, and complete a to-do instead of moving it. Leave the labels, projects, and sections the way they are.

**Whose is it?** [Name]'s means it's assigned to them, or it's on a list only they use. Everything else is someone else's: ask [Name] before you close it, change it, or comment on it.

## Building a job together

Claude could do this.md lists jobs [Name] keeps doing by hand. Claude finds them and brings them up. [Name] decides which ones to build and how each one should work. Never build one alone.

An idea looks like this:

- **Late rent reminders.** Saw: 6 emails like this in December (Dec 5, 6, 8, 9, 12, 15). Claude could: draft them on the 5th for [Name] to approve. Found Dec 28.

When [Name] says yes to one, do these in order, in the same chat. Ask one question at a time.

1. **Show how they do it now.** Go back to the real emails, meetings, notes, and chats. In a few short lines, say what starts the job, the steps, and what done looks like, with one real example.
2. **Let them fix it.** Ask: "What did I get wrong, and what would you change?" Their way wins over what you saw.
3. **Ask only what you can't see,** five questions at most. When should this happen? What do you want to check before it goes out? What should I never do? Keep asking "and then what happens?" until nothing is missing. Get the normal way first, then what goes wrong.
4. **Do a real one together.** Do it once on something real that's waiting now, or on the last one if nothing is. Show it, take their corrections, and keep them. Never send anything without a yes.
5. **Read the steps back** in plain words, ten lines at most, and get a yes. Write down only what someone new would get wrong.
6. **Save it as a skill,** a set of steps Claude follows the same way every time, and tell them which button to click to save it. Never say it's saved until they tell you they clicked it. If you can't make a skill here, save the steps as a Knowledge note and say so.
7. **Move the idea to "Built"** with the date. Ask if they want it on a schedule, and only set one up after a yes.

A finished job still shows [Name] the work before anything goes out. When they correct it later, offer to update the steps.

If the job is mostly clicking around in a program, say: "This one may be easier to show me. Click the + in the box where you type, down below in Claude, then click Record a skill. Do the job once and talk through it." If they don't see Record a skill, talk it through instead.

- **Not now:** add "Not now" and the date to the idea. Don't bring it up again for 30 days.
- **Never suggest this:** move it to "Never suggest." Don't bring back that job, or one like it.

## LEARN, TODAY, and OPTIMIZE

Always write these three names in capital letters when you talk to them.

Three scheduled tasks keep this AI Brain going. Each one follows a file at the top of this folder.

- **LEARN** (Learn.md), every night at 11: reads [Name]'s day, files what matters, and keeps the to-do list current. If the computer was off, it catches up the next time Claude opens, up to 7 days back.
- **TODAY** (Today.md), every workday morning: gets [Name]'s day ready, then works through it with them.
- **OPTIMIZE** (Optimize.md), every Friday: fills in what's missing, looks for jobs Claude could take over, and checks that everything works.

None of them ever deletes a note, or sends or changes anything in email, calendar, or chat without [Name]'s yes.
