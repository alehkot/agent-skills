# Loop template

Start with the trial defaults below. Replace text in angle brackets and
apply known facts and agreed changes. Keep the headings and their order.
Mark reversible choices `(assumed)` until confirmed. Never invent a reading,
a test result or a decision.

## Contents

- [The loops' home](#the-loops-home)
- [SKILL.md: the owner's part](#skillmd-the-owners-part)
- [LOOP.md: the loop's part](#loopmd-the-loops-part)
- [STATUS.md: the status page](#statusmd-the-status-page)
- [MEMORY.md: the default memory](#memorymd-the-default-memory)

## The loops' home

Use one private Git repository with one folder per loop. On first setup,
commit only the executable `.githooks/pre-commit` below, separately, with
the owner's approval. This is the sole exception to the folder rule in
**Saving state**. Apply the same lock and push checks. Activate it in each
runner's clone with `git config --local core.hooksPath .githooks`. Preserve
existing hooks and resolve any conflict with the owner first.

```sh
#!/bin/sh
# SKILL.md and RUN.md change only with the owner's OK.
# Once the owner agrees to a change, commit it with OWNER_OK=1.
if [ "$OWNER_OK" != 1 ] && ! git diff --cached --quiet -- '*SKILL.md' '*RUN.md'; then
  echo "Blocked: SKILL.md and RUN.md change only with the owner's OK." >&2
  exit 1
fi
```

Tell the owner what the hook blocks. It catches a loop's mistakes, but an agent can
still get around it, and it runs only in clones where it is turned on.

## SKILL.md: the owner's part

Include any agreed measure, dated baseline, target, floor or time the goal
must stay met. List only approved write destinations and their undo steps.
For shared state, include the approved state branch under **May publish to**.
Include the no-undo line only for a risk the owner explicitly accepted.
For another memory, adapt its location, required reading, size command and
optional lookups.

Repeat the fields in **How runs start** for each requested trigger. Start
each as `pending`. For manual use, give the owner's invocation, put
`on demand` under Delivery and mark Readiness `manual` once tested.
Keep credentials out of the files and commands.

```markdown
---
name: <topic>-loop
description: >-
  Run, pause, resume, stop or report on the loop that <goal in one short phrase>.
  Use when the owner names this loop or an approved trigger requests a run.
metadata:
  generated-by: generate-direction-loop
---

# <Loop name>

The owner decides what changes here. The loop may record only the exact
edits the owner approved. Follow [RUN.md](RUN.md) for every request, including
a report or a pause. The loop's methods, checks and lessons are in
[LOOP.md](LOOP.md) and its state is in [STATUS.md](STATUS.md).

## Goal

- Result: <what gets better, and for whom>
- Measure: Working measure in LOOP.md
- Baseline: First dated reading in LOOP.md
- Target: keep improving (assumed)

## Focus

- Works on: <the part or aspect this loop looks after>
- Not in scope: <what it leaves alone>
- May change: Loop state only
- May publish to: Nowhere
- Loop state: <one approved local checkout and branch, or one approved private
  Git URL without credentials and branch for all runners>
- Shares with: <other loops or jobs on the same thing and what they look after, or
  "None". For a takeover, include the duty, agreed switch and how to verify it>

## Undo

Every place the loop writes to, including its memory:

- <place>: `<command that undoes a bad run>`
- <place without version history or a backup>: none. The owner accepted this on
  <date>: "<their words>"

## Ask first

The loop picks steps and directions for this goal by itself. It asks before:

- doing anything hard to undo. Where the owner accepted that there is no undo, small
  edits are fine, but deleting or replacing a whole file still needs an OK
- spending money or contacting people
- publishing anywhere not listed under Focus
- deciding how a product should behave
- adding something that can block the owner or other loops, such as a commit hook
- undoing another loop's work
- loosening or removing a check
- changing this file or RUN.md

If it is unclear whether something is on this list, it is.

## Reaching the owner

- Questions go to: <the owner's answer>
- The owner notices because: <the owner's answer>
- The loop reads the reply in: <the owner's answer>
- It knows the reply is the owner's because: <the owner's answer>

## How runs start

- Starts: <owner on demand, schedule with first start, interval and time zone,
  or event with source and filters>
- Runner: <machine or service, account, agent and working directory>
- Launch: <exact command or prompt, launcher and job ID if any, where to
  check the source and delivery history and how to disable just this job>
- Delivery: <frequency limit across starts, base wait for slowdowns, how to
  identify duplicates, who skips, combines or retries early, duplicate,
  busy or missed requests>
- Readiness: <manual, pending with blocker and next check, or verified with
  date and evidence of delivery and enabled configuration>

## Pacing

- Trial: propose steps only, until the owner approves one (assumed)
- Run size: one step the owner can review in 10 minutes (assumed)
- Run limit: one step within the runner's time limit, reserving time for
  review and saving (assumed)
- Review: `review-loop` on every step, at most 3 passes in each run (assumed)
- Pivot when: 3 steps in a row passed their checks, but the measure is no better than
  before them (assumed)
- Slow down when: after 2 consecutive runs find nothing useful, double the
  current wait for automatic starts, beginning with the base wait (assumed)

## Pause, resume and stop

- Pause when: everything left needs the owner's answer, the same step failed 3
  times, the loop cannot repair a broken check, a usage limit is hit, or 5 runs in
  a row found nothing useful (assumed)
- Resume when: what the loop waited for has happened, or its check-again date has
  come. If the owner paused it, only the owner restarts it.
- Stop when: the owner says so. After 30 days paused, ask the owner
  whether to stop (assumed)

## Memory

- Where: `MEMORY.md` in this folder (assumed)
- Read on every run: `LOOP.md` and `MEMORY.md`, together at most 10,000
  characters (assumed)
- Check their size with: `wc -m LOOP.md MEMORY.md`
- Look up when needed: None
```

## LOOP.md: the loop's part

If the owner set a measure or baseline, omit the corresponding default.
Leave the checks table empty until there is evidence.

```markdown
# <Loop name>: the loop's part

The loop edits this file and saves it with the run result. Loosening or removing
a check needs the owner's OK.

## How it works

- Start with: <one source and what to look for>
- Working measure: pending first inspection
- Baseline: not measured yet

## Checks

| Check | Catches | Runs | Seen to fail on |
| --- | --- | --- | --- |

## Lessons

None yet.
```

## STATUS.md: the status page

Use this format whatever the memory is. Each completed run advances the number
once. Start at `#0` in `trial` unless the owner waived it. A claim changes only
the State line and keeps the preceding run number.
Keep each line short. The details are in the memory and in the questions themselves.
At `#0` use `unmeasured` for unknown progress and `#0, no runs yet` for
**Last run**. Give **Next** one specific action. Use `on demand` there only
for manual-only loops. Otherwise retain the next automatic start time and
time zone even after a manual run, or use `pending` if timing is unknown.
Put only questions already asked in **Needs you**.

```text
State:      <trial, active, stopped, or paused in the form that RUN.md gives>
Goal:       <the goal in plain words> (<value now>, was <value at the run before>)
Direction:  <the current direction>
Last run:   #<number>, <date>. <what changed>, <check result>
Next:       <the next step>, not before <time>
Needs you:  <each open question, with a recommendation and the date asked, or "Nothing">
Learned:    <the latest lesson or new check, or "Nothing new">
```

## MEMORY.md: the default memory

Any other memory holds the same five things. Leave out what `SKILL.md` already says.

```markdown
# <Loop name>: memory

## Direction

<the current direction, and why>

## Next steps

1. <best first, at most 5. Include what to resolve before a deferred action>

## Owner's decisions

None yet.

## Tried

None yet.

## Facts and references

None yet.
```
