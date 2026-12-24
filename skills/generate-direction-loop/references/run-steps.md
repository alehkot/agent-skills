# Run steps

Every loop has an identical copy of this file, named `RUN.md`. A loop never edits
its copy. Its own way of working goes in `LOOP.md`. One trigger is one run. If asked
only to pause, resume, stop or report, do that.

## 1. Check whether to run

Pull the loops' repository if it has a remote. Read `SKILL.md`, `STATUS.md`, `LOOP.md`
and the memory that is read on every run. Look for new replies from the owner. If a
file is missing or unreadable, tell the owner and end. Do not rebuild it from guesses.

End without other work if:

- The loop is stopped, or it is paused and not due to resume.
- Another run is in progress and within the run limit. If it is past the limit, it
  was cut off: check what it left behind, then continue.
- `STATUS.md` says "not before" a later time, and the owner did not start this run.

Otherwise add `running since <time>` to the state in `STATUS.md`.

## 2. Measure the goal

Read the last runs with `git log -p -6 -- STATUS.md`. Compare today's value with
theirs, and count runs for the pacing and pause rules there, not from memory. When
an AI judges the result, use the model and prompt named in `LOOP.md`, and count a
small gain only if a second reading agrees. If the owner's experience contradicts
the measure, look into the measure first. After a pause, check which open items in
memory are still true.

## 3. Choose one thing

- **Build a check** if agents cannot check this work yet.
- **Take the next step** if the current direction still makes sense.
- **Look for directions** if the next steps have run out or the goal has stopped
  moving. Use the goal's data, recent changes, the owner's messages and saved
  references. Keep at most 5, best first.
- **Pivot** if the pivot rule in `SKILL.md` is met or the owner asks for it. A
  pivot changes the direction, never the goal.
- **Ask the owner** if the best move is under **Ask first** in `SKILL.md`.
- **Do nothing** if nothing is worth doing. That is a normal run.

## 4. Act

Start from the latest version of the work, and stay within the focus and run size
in `SKILL.md`. Just before saving or publishing, look again for changes by others
and new replies from the owner. Never undo another loop's work without asking.

In a trial, propose the step instead of doing it. When the owner approves one, do
it and set the state to `active`.

If available, use the `brief-and-dispatch` skill to give work to another agent,
`review-loop` before publishing a risky step, and `handoff` to go on in a new session.

## 5. Check

Run every check in `LOOP.md` that covers the step. If one fails, fix or undo the
step in this run. Never loosen or skip a check to make a step pass.

## 6. Learn

- **A new kind of mistake:** add one line to **Lessons** in `LOOP.md`.
- **The same kind of mistake again,** even with different details: the note was not
  enough. Add a check that catches it earlier, such as a linter rule, a hook or a
  script, not more of the checks that missed it. Show that it works, then delete
  the note. Ask first if it can block the owner or other loops.
- **A better way to work:** update **How it works** in `LOOP.md`.
- **A problem in the owner's part:** suggest the change to the owner. Once they
  agree, make it and commit it with `OWNER_OK=1`.

## 7. Record and report

Put each thing in one place, and replace old text instead of adding to it:

- **`LOOP.md`:** what changes how this loop runs.
- **Memory:** the direction, next steps and what was tried; the owner's decisions
  and pivots, in their own words with the date; gotchas, important facts and
  references. When a direction ends, record why and what would justify trying it
  again.
- **`STATUS.md`:** the state right now, without `running since`, and when the next
  run may start. Keep the seven lines, each one short, and number every run.

Check the size with the command in `SKILL.md`. If it is over the limit, remove old
detail but keep the owner's decisions. Never store passwords, keys or other
secrets, only where they are kept.

Commit only this loop's folder, and push if the repository has a remote. End your
message with the status page, copied as it is.

## Ask, pause, resume and stop

- **Ask** in the way `SKILL.md` describes, with all your open questions at once. Give
  the evidence, your recommendation and what each question blocks. Do not wait for
  the answer: do work that does not depend on it, or end. Silence is never a yes.
- **Pause** when a condition in `SKILL.md` is met or the owner says so. Write down
  the reason, who paused it, what ends the pause and when to check again.
- **Resume** when that condition is met, unless the owner paused it.
- **Stop** when a condition in `SKILL.md` is met or the owner says so. Turn off the
  schedule, or tell the owner how to. Keep the files.
