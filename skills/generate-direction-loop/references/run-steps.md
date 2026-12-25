# Run steps

Every loop has an identical copy of this file, named `RUN.md`, and never edits it. Its
own way of working goes in `LOOP.md`. One trigger is one run. If asked only to pause,
resume, stop, report or add a rule, do that and commit. A report is the status page.

## Contents

- [1. Check whether to run](#1-check-whether-to-run)
- [2. Measure the goal](#2-measure-the-goal)
- [3. Choose one thing](#3-choose-one-thing)
- [4. Act, check and review](#4-act-check-and-review)
- [5. Look back](#5-look-back)
- [6. Record and report](#6-record-and-report)
- [Ask, pause, resume and stop](#ask-pause-resume-and-stop)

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
`SKILL.md` against these runs, not from memory. For the pivot rule, leave out runs that
only fixed a problem from **Lessons**. When an AI judges the result, use the model and
prompt named in `LOOP.md`, and count a small gain only if a second reading agrees. If the
owner's experience contradicts the measure, look into the measure first. After a pause,
check which open items in memory are still true.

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

## 4. Act, check and review

Start from the latest version of the work, and stay within the focus and run size in
`SKILL.md`. Before saving or publishing, look again for changes and owner replies.
Keep work that is not ready to publish on its own branch.

In a trial, propose the step instead of doing it. The state stays `trial` until the
owner approves one. Then do that step and set the state to `active`.

If the next step is to fix a problem from **Lessons**, fix its cause once for every line
that shares it. Repair what is broken, and catch a mistake at the earliest place that can:
a linter rule while editing, a hook before a commit, or a script during the run, not more
of the checks that missed it. Show that it works, then delete those lines. If it can
block others, ask first and run it only in this loop until then.

Run every check in `LOOP.md` that covers the step. If one fails, fix or undo the
step in this run. Never loosen or skip a check to make a step pass.

When the checks pass, review the step before you publish it, also a small one: run the
skill `review-loop` with at most 3 passes, unless **Pacing** in `SKILL.md` says otherwise.
A step that could lose data or break something gets the skill's own limits instead. If
you do not have the skill, read the whole change again as if someone else had made it.
Use `brief-and-dispatch` to give work to other agents.

## 5. Look back

Complain about this run, also if it changed nothing. What slowed you down, broke or was
found late? It can be a flaky check, a broken script, an outdated page, or a mistake that
only the review or the owner found. Complain about the setup, not about yourself: what
should have caught the mistake earlier?

Note the two worst at most, and only what cost a retry, real time or damage in this run.
One extra command is not worth a note, and none is a normal answer. Do not fix the cause
now.

- **A new problem:** add one short line to **Lessons** in `LOOP.md`: what happened, what
  to do until it is fixed, how to see it again, what it cost, and the run.
- **The same kind of problem again,** even with different details, or one that stopped
  this run: add this run and its cost to its line, and make the fix of its cause the next
  step. If this run was such a fix, the goal goes first. If the cause is outside the
  focus, ask the owner instead, and say what it has cost so far.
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
detail, such as lessons from a single old run, but keep the owner's decisions. Never
store a password, key or other secret: write down where it is kept.

Commit only this loop's folder, and push if the repository has a remote. Always end your
message with the whole status page, copied as it is.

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
