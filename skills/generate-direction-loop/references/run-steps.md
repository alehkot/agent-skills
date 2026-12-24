# Run steps

Every loop has an identical copy of this file, named `RUN.md`, and never edits it. Its
own way of working goes in `LOOP.md`. One trigger is one run. If asked only to pause,
resume, stop, report or add a rule, do that and commit. A report is the status page.

## 1. Check whether to run

Go to the loops' repository, and pull if it has a remote. Edit its files there: agents
can be refused when they edit through a link. Read `SKILL.md`, `STATUS.md`, `LOOP.md`
and the memory that is read on every run. Look for new replies from the owner. If a
file is missing or unreadable, tell the owner and end. Do not rebuild it from guesses.

End without other work if:

- The loop is stopped, or it is paused and not due to resume.
- Another run is in progress and within the run limit. If it is past the limit, it
  was cut off: check what it left behind, then continue.
- `STATUS.md` says "not before" a later time, and a schedule, not the owner, started
  this run. Go on anyway if what a pause waited for has happened.

Otherwise add `running since <time>` to the state in `STATUS.md`.

## 2. Measure the goal

Read the last runs with `git log -p -6 -- STATUS.md` and compare today's value with
theirs. Before you pick a step, check the pivot, slow down, pause and stop rules in
`SKILL.md` against these runs, not from memory. When an AI judges the result, use the
model and prompt named in `LOOP.md`, and count a small gain only if a second reading
agrees. If the owner's experience contradicts the measure, look into the measure first.
After a pause, check which open items in memory are still true.

## 3. Choose one thing

Take the first that fits:

- **Pivot** if the pivot rule in `SKILL.md` is met or the owner asks for it. A
  pivot changes the direction, never the goal.
- **Build a check** if agents cannot check this work yet.
- **Take the next step** if the current direction still makes sense.
- **Look for directions** if no steps are left or the goal has stopped moving. Use the
  goal's data, recent changes, owner messages and saved references. Keep the best 5.
- **Ask the owner** if the best move is under **Ask first** in `SKILL.md`.
- **Do nothing** if nothing is worth doing. That is a normal run.

## 4. Act and check

Start from the latest version of the work, and stay within the focus and run size in
`SKILL.md`. Before saving or publishing, look again for changes and owner replies.
Keep work that is not ready to publish on its own branch.

In a trial, propose the step instead of doing it. The state stays `trial` until the
owner approves one. Then do that step and set the state to `active`.

Before you publish a step that could lose data or break something, run the skill
`review-loop` if it is available. Use `brief-and-dispatch` to give work to other agents.

Run every check in `LOOP.md` that covers the step. If one fails, fix or undo the
step in this run. Never loosen or skip a check to make a step pass.

## 5. Learn

- **A new kind of mistake:** add one line to **Lessons** in `LOOP.md`.
- **The same kind of mistake again,** even with different details: the note was not
  enough. Add a check that catches it earlier, such as a linter rule, a hook or a
  script, not more of the checks that missed it. Show that it works, then delete
  the note. If it can block others, ask first and run it only in this loop until then.
- **A new rule from the owner:** add a check for it if a script can find mistakes.
- **A better way to work:** update **How it works** in `LOOP.md`.
- **A problem in `SKILL.md`:** suggest a change. After a yes, commit with `OWNER_OK=1`.

## 6. Record and report

Put each thing in one place, and replace old text instead of adding to it:

- **Memory:** the direction, next steps and what was tried; the owner's decisions and
  pivots, in their own words with the date; gotchas, important facts and references.
  When a direction ends, record it like this:
  `<direction>: <why it ended>. Try again if <what has to change>.`
- **`STATUS.md`:** the state right now, without `running since`, and when the next
  run may start. Keep the seven lines, each one short, and number every run.

Check the size with the command in `SKILL.md`. If it is over the limit, remove old
detail but keep the owner's decisions. Never store a password, key or other secret:
write down where it is kept.

Commit only this loop's folder, and push if the repository has a remote. End your
message with the status page, copied as it is.

## Ask, pause, resume and stop

- **Ask** once, in the way `SKILL.md` describes, with all open questions together. Give
  the evidence, your recommendation and what each question blocks. Do not wait for
  the answer: do work that does not depend on it, or end. Silence is never a yes.
- **Pause** when a condition in `SKILL.md` is met or the owner says so. The state is
  then `paused by <who> on <date>: <why>. Resumes when <what>. Check again <date>`.
  Check again after 30 days at most.
- **Resume** when that condition is met, unless the owner paused it.
- **Stop** when a condition in `SKILL.md` is met or the owner says so. Turn off the
  schedule, or tell the owner how to. Keep the files.
