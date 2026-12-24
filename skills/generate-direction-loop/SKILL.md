---
name: generate-direction-loop
description: >-
  Create a new skill for an ongoing loop that works toward a goal over many
  separate runs, remembers what it learned and chooses its own next direction.
  All generated loops share the same run steps and status page. Each has its own
  goal, checks, memory, pacing, pause and stop conditions, and way to reach its
  owner. Use to set up a recurring improvement, maintenance, research or learning
  loop, or to change or update a loop this skill created. Not for running an
  existing loop, for a task with a finish line, or for a routine that repeats the
  same steps.
---

# Generate Direction Loop

Create one skill for each loop, so any agent can run it and all loops behave
alike. A generated loop works without this skill installed.

A loop picks its own next step toward a goal. A task with a clear finish needs no
loop, and a routine that repeats the same steps is an ordinary skill. If the
request is one of those, say so and stop.

Each loop is one folder. [loop-template.md](references/loop-template.md) has the
format of every file except `RUN.md`.

| File | Contents | Who changes it |
| --- | --- | --- |
| `SKILL.md` | Goal, focus, limits, contact, pacing, pause and stop conditions | The owner |
| `RUN.md` | The run steps, identical in every loop | Only an update from this skill |
| `LOOP.md` | How this loop works, its checks and its lessons | The loop |
| `checks/` | Scripts for its checks, if it needs any | The loop |
| `STATUS.md` | The status page, in the same format for every loop | The loop, on every run |
| `MEMORY.md` | Direction, decisions, history and references, unless the owner picks another memory | The loop |

## Create a loop

1. **Find the loops' home.** All generated loops live in one private repository
   and are linked into each agent's skills folder. Look in the folders where this
   skill is installed for skills whose metadata says
   `generated-by: generate-direction-loop`, and follow their links. If there are
   none, propose a location in step 5. Never use this skill's own repository or a
   public one.
2. **Look before asking.** Read the project or notes, their instructions and their
   existing checks. Read the `SKILL.md` of every other loop, and look for other
   scheduled jobs that work on the same thing. If this loop replaces an older one,
   carry over its decisions and lessons, and ask before turning the old one off.
3. **Draft the owner's part.** Fill in what you found, and mark each value you
   chose for the owner as `(assumed)`, also the measure and the target. If another
   loop or job works on the same thing, give this loop a different part or aspect of
   it. Draft the matching change to the other one too: its **Focus** if it is a
   generated loop, otherwise its instructions. Propose runs no more often than the
   measure or its sources change. For every place the loop will write to, including
   its memory, look for version history or a backup and fill in **Undo**. Never
   assume there is one.
4. **Prove the checks.** Measure the goal now, for the baseline. For each likely
   mistake, find the earliest place to catch it: while editing (a linter or type
   check), before a commit (a hook), during the run (a script), and only then in CI
   or review. Show that each check passes on a good case and fails on a known bad
   one, without touching the real work. If agents cannot check the work yet, building
   that check is the loop's first step. For a check that relies on an AI's judgment,
   name its model and prompt in `LOOP.md`, run it twice on the same work to see how
   much it varies, and use the `agent-evals` skill when it is available.
5. **Ask the owner once.** Show the draft and any change to another loop or job,
   and ask about these together:
   - **How to reach them.** The owner has to explain this. Do not offer a default
     or finish without it. The answer must cover where questions go, how the owner
     notices one, where the loop reads the reply and how it knows the reply is
     theirs. Pausing until they reply in the chat is a valid answer. In that case,
     add "a question is waiting" to **Pause when**.
   - **Which memory to use.** Recommend one, as described below.
   - **Places without an undo.** If a place the loop writes to has no version
     history or backup, say what could be lost for good, and offer a fix, such as
     a private Git repository or a copy before each run. The owner has to choose the
     fix or say that they accept the risk. A general OK to the draft is neither, and
     setup does not finish until they choose.
   - **What starts a run.** The owner by hand, or a schedule, and at what time.
   - **Where loops live,** if they have no home yet.
   - **Assumed values that would change what the loop does,** the measure first.
     Values without an answer stay `(assumed)`. Silence is not agreement.
6. **Write the files** once the owner agrees. Set up the loops' home if it is new.
   Fill in the template, copy [run-steps.md](references/run-steps.md) unchanged to
   `RUN.md`, and commit with `OWNER_OK=1`, which the hook needs for the owner's
   part. Link the folder into the skills folders last, because a linked skill is
   live at once.
7. **Test the loop.** Confirm each of these, and report any that you could not:
   - `RUN.md` is identical to `run-steps.md`, and no `<placeholder>` from the template
     is left in the other files.
   - The commit hook blocks a change to `SKILL.md` and allows one to `LOOP.md`.
   - A test entry can be written to the memory, read back, and undone the way
     **Undo** says. Skip the undo only where the owner accepted that there is none.
   - A test question reaches the owner, and the loop can read the reply.
   - A run can open its sources, run its checks, save its files and publish. Nobody
     can approve anything in a scheduled run, so test that one the way the scheduler
     starts it.

   After that, make any agreed change to another loop or job. Doing it earlier would
   leave its old work to nobody.
8. **Report** the folder, the assumed values, and how to start, pause and stop the
   loop. Creating a loop does not start it. Add a schedule only when the owner
   asks, using the runtime's own scheduler. Its prompt names the loop's skill and says
   that a schedule started the run, so the loop does not take it for the owner. Put
   nothing else in it, because rules copied into a prompt go out of date.

## Choose the memory

The owner decides. Recommend `MEMORY.md` unless another row fits better:

| Memory | Choose it when | Watch out for |
| --- | --- | --- |
| `MEMORY.md` in the loop's folder | Default | It grows, so keep to the size limit |
| Several Markdown files | The loop collects a lot of history or references | Read only a short current file on every run |
| Obsidian vault | The owner wants to read, link or edit it there | Follow the vault's own rules. It works only where the vault is |
| SQLite | There are many similar records to look up or count | Changes are hard to review, so save a copy before each run |
| GitHub file or issue | The loop runs on another machine | Other people and agents can write there too |

Any other store can work. Test the choice, whatever it is:

1. The loop can read and write it, and its own folder, from where it will run.
2. No other loop writes to the same file, folder or table.
3. A bad run can be undone, with version history or a backup that you have seen.
4. The part read on every run has a size limit that a command can measure.
5. The owner can read the direction and their own decisions in it.
6. It holds no passwords, keys or other secrets, only where they are kept.

Do not accept a choice that fails 1 or 2. Explain what would fix it. If it fails 3,
the owner has to fix that or accept the risk, as in step 5. For the others, warn
the owner and record their choice.

## Change or update a loop

- **The owner changes their part,** such as the goal, limits, contact or memory:
  show the new text, edit `SKILL.md` once they agree, and commit with
  `OWNER_OK=1`. Remove what no longer applies from the other files and the
  schedule. A new goal needs a new baseline and its checks proved again. A new
  memory replaces the old one, so move over what still matters. Any new place the
  loop writes to needs an undo or the owner's acceptance, as in step 5.
- **This skill has newer run steps:** update a loop only when the owner asks. Show
  how `run-steps.md` differs from the loop's `RUN.md`, then replace that file. Do
  not touch `LOOP.md`, `STATUS.md` or the memory.
