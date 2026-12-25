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

Before reading, copying or backing up any memory, including a predecessor's
notes and existing memory on updates, verify it is free of secrets without
printing values. Use a local check that reports findings by location only or
a verified view that excludes secrets. If unsafe or uncertain, leave it alone
and ask for a clean source. Apply this rule during tests and migration too.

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
   existing checks. Read the `SKILL.md` and `RUN.md` of every other loop. Identify
   all writers to the proposed checkout or branch, including scheduled jobs.
   Check compatibility under **Saving state** before reusing either. Also look
   for jobs that work on the same thing. If this loop replaces an older one,
   carry over its decisions and lessons, and ask before turning the old one off.
3. **Draft the owner's part.** Fill in what you found, and mark each value you
   chose for the owner as `(assumed)`, also the measure and the target. If another
   loop or job works on the same thing, give this loop a different part or aspect of
   it. Draft the matching change to the other one too: its **Focus** if it is a
   generated loop, otherwise its instructions. Propose runs no more often than the
   measure or its sources change. For every place the loop will write to, including
   its memory, look for version history or a backup and fill in **Undo**. Never
   assume there is one. Undo a run's claim and result together. Reverting just
   the result would restore a stale claim. Preserve intervening work.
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
   - **Where loops live and save state.** Confirm one local checkout and branch,
     or one private Git URL and existing branch shared by every runner. Record this
     in **Focus**. A configured remote alone gives no permission to push.
     If other writers are incompatible, agree on a separate clone and branch
     for this loop or coordinate their upgrade with the owner. Never silently
     change another loop or copy local-only history into a shared branch.
   - **Assumed values that would change what the loop does,** the measure first.
     Values without an answer stay `(assumed)`. Silence is not agreement.
6. **Write the files** once the owner agrees. Set up the loops' home if it is new.
   Follow **Saving state** in [run-steps.md](references/run-steps.md) before
   editing the checkout and when saving, including during updates. With owner
   approval, install the shared hook once as described in the template. Never
   edit a loop with an outstanding claim.
   For a replacement, put the old job, duty and agreed transfer in **Shares with**.
   Keep that duty with the old job until step 8.
   Fill in the template, copy the run steps unchanged to `RUN.md` and commit
   with `OWNER_OK=1`, which the hook needs for the owner's part. Link the folder
   only when ready for testing.
7. **Test the loop.** Confirm each of these, and report any that you could not:
   - `RUN.md` is identical to `run-steps.md`, and no `<placeholder>` from the template
     is left in the other files.
   - The commit hook blocks a change to `SKILL.md` and allows one to `LOOP.md`.
   - A test entry can be written to the memory, read back, and undone the way
     **Undo** says. Skip the undo only where the owner accepted that there is none.
   - A test question reaches the owner, and the loop can read the reply.
   - Using reversible test data, a runner can claim a run, exclude a second runner,
     open sources, run checks, save and release the claim. Test publication only
     where allowed. Test scheduled access as the scheduler, without interactive
     approvals. Leave the real loop at run #0.
8. **Arrange the start and report.** Setup starts no run. After the tests pass,
   install and verify a schedule only if requested, using the runtime's scheduler.
   Its prompt names the loop's skill and says a schedule started the run. Keep all
   other rules in the loop.

   Keep each duty with the old job until the replacement can perform it at the
   next agreed time. Verify the trigger, successful tests, required access and
   permissions (including any required publication), and absence of a blocking
   pause or claim. Require first-step approval or an explicit trial waiver too.
   Only then make the agreed switch and verify both jobs' responsibilities.
   Leave other duties intact. An earlier gap requires explicit owner acceptance
   of that gap. That acceptance grants no permission to act.
   For a pending transfer, report who still covers the duty, what blocks the
   change or schedule and how to finish it.
   Report the folder, assumptions and how to start, pause and stop the loop.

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

Reject a choice that fails 1, 2 or 6. If 3 fails, the owner
has to fix that or accept the risk, as in step 5. For 4 or 5, warn the owner and
record their choice.

## Change or update a loop

Coordinate with all writers as in steps 2 and 5. Wait for outstanding runs
to finish. Confirm any missing state location. Use **Saving state** in the
new run steps. For a coordinated upgrade, keep incompatible writers off the
checkout and branch until all are ready. Verify each runner's links, state
location and hook before restarting it.

- **The owner changes their part,** such as the goal, limits, contact or memory:
  show the new text, edit `SKILL.md` once they agree, and commit with
  `OWNER_OK=1`. Remove what no longer applies from the other files and the
  schedule. A new goal needs a new baseline and its checks proved again. A new
  memory must pass the same selection checks before moving what still matters.
  Any new place the loop writes to needs an undo or the owner's acceptance,
  as in step 5.
- **This skill has newer run steps:** update a loop only when the owner asks.
  Show the differences in `RUN.md`. Check **Focus** and **Undo** for compatibility.
  Add the approved state location if missing. Undo new results with their claims
  as in step 3 and keep the old procedure for runs without claims. Test both on
  disposable data. Get approval for all required edits before switching. Commit
  the exact new `RUN.md` and any approved `SKILL.md` changes together with
  `OWNER_OK=1`. Leave `LOOP.md`, `STATUS.md` and memory untouched.
