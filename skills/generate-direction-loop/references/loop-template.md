# Loop template

Copy each block and replace the text in angle brackets. Keep the headings and
their order. Values marked `(assumed)` are defaults to propose. Remove the mark when
the owner agrees to a value.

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

```markdown
---
name: <topic>-loop
description: >-
  Run, pause, resume, stop or report on the loop that <goal in one short phrase>.
  Use when the owner names this loop or its schedule starts it.
metadata:
  generated-by: generate-direction-loop
---

# <Loop name>

This file is the owner's part. The loop does not edit it, and suggests changes to
the owner instead. Follow [RUN.md](RUN.md) for every request, also for a report or a
pause. The loop's own methods, checks and lessons are in [LOOP.md](LOOP.md), and its
state is in [STATUS.md](STATUS.md).

## Goal

- Result: <what gets better, and for whom>
- Measure: <how and how often it is measured, and where the data comes from>
- Baseline: <value and date>
- Target: <value, or "keep improving" with the lowest acceptable value>

## Focus

- Works on: <the part or aspect this loop looks after>
- Not in scope: <what it leaves alone>
- May change: <files, repositories, notes or accounts, and where it may add checks>
- May publish to: <places, or "Nowhere">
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

## Pacing

- Starts: <what starts a run, and how often>
- Trial: propose steps only, until the owner approves one (assumed)
- Run size: one step the owner can review in 10 minutes (assumed)
- Run limit: <when to stop work and save progress, including review time> (assumed)
- Review: `review-loop` on every step, at most 3 passes in each run (assumed)
- Pivot when: 3 steps in a row passed their checks, but the measure is no better than
  before them (assumed)
- Slow down when: 2 runs in a row find nothing useful; double the wait (assumed)

## Pause, resume and stop

- Pause when: everything left needs the owner's answer, the same step failed 3
  times, the loop cannot repair a broken check, a usage limit is hit, or 5 runs in
  a row found nothing useful (assumed)
- Resume when: what the loop waited for has happened, or its check-again date has
  come. If the owner paused it, only the owner restarts it.
- Stop when: the goal is met and stays met for <time>, or the owner says so. After
  30 days paused, ask the owner whether to stop (assumed)

## Memory

- Where: <path, vault folder, database or address>
- Read on every run: `LOOP.md` and <files or query>, together at most 10,000
  characters (assumed)
- Check their size with: `<command>`
- Look up when needed: <files or query, or "None">
```

## LOOP.md: the loop's part

```markdown
# <Loop name>: the loop's part

The loop edits this file and saves it with the run result. Loosening or removing
a check needs the owner's OK.

## How it works

<sources to read, commands to use and how a usual step goes>

## Checks

| Check | Catches | Runs | Seen to fail on |
| --- | --- | --- | --- |
| <command or steps; for an AI's judgment, also its model and prompt> | <mistake> | <while editing, before a commit, during the run or in CI> | <bad case and date> |

## Lessons

- <what happened>: <what to do until it is fixed>. See it: <command or place>. Cost:
  <time, retries or damage>. (run <number>)
```

## STATUS.md: the status page

Use this format whatever the memory is. Each completed run advances the number
once. Start at `#0` in `trial` unless the owner waived it. A claim changes only
the State line and keeps the preceding run number.
Keep each line short. The details are in the memory and in the questions themselves.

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

1. <best first, at most 5>

## Owner's decisions

- <date>: "<the owner's words>". <what it changes. Skip answers that SKILL.md holds>

## Tried

- <direction or idea>: <result>. Try again if <what would justify it>.

## Facts and references

- <gotcha, important fact or link> (run <number>)
```
