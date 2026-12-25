---
name: generate-direction-loop
description: >-
  Create a new skill for an ongoing loop that works toward a goal over many
  separate runs, remembers what it learned and chooses its own next direction.
  All generated loops share the same run steps and status page. Each has its own
  goal, runner, triggers, pacing, checks, memory, pause and stop conditions, and
  way to reach its owner. Use to set up a recurring improvement, maintenance,
  research or learning loop, or to change a loop this skill created, including
  where it runs and what starts it. Not for running an existing loop, a task
  with a finish line, or a routine that repeats the same steps.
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

## Create a loop

Leave the loop at run `#0`. A useful first trial can be as small as reading
one source, proposing one step and saving the result. Verify the starts the
owner requested. A blocked start stays pending without holding up other
approved starts.

| Decision | What to do |
| --- | --- |
| Required to start | Establish the goal, one readable source, limits, owner contact, safe private state and one approved way to run. |
| Safe to infer | Choose a name, first direction, memory file and trial pacing. Mark reversible choices `(assumed)`. |
| Leave to the loop | Inspect the work, choose a measure, take a baseline and prove checks as they become relevant. |
| Clarify later | Ask before a choice changes the intended outcome, expands access, costs money or is hard to undo. |

### Ask only about blockers

Read the relevant instructions and just enough of the project to identify
a first source and step. Check for overlapping duties and all writers to
the proposed checkout or branch, including unattended jobs. Skip unrelated
loops and launcher surveys. Leave the baseline and project checks to the loop.

Use the owner's instructions and facts you can verify. If anything essential
is missing, propose one short plan and ask only about the gaps in one round.
If everything is covered, proceed without asking again.

- **Goal and limits.** Clarify ambiguity only if it changes what the first
  run can safely do. Without permission to change the project, limit writes
  to loop state and publish nothing to the project.
- **Contact.** The owner must supply the route. One answer can cover where
  questions go, how the owner notices, where replies arrive and how the loop
  recognizes the owner. If they say to wait for their reply here, use the
  owner chat and add "a question is waiting" to **Pause when**.
- **State.** Find the private loops repository by following installed skills
  marked `generated-by: generate-direction-loop`. If none exists, propose a
  private home outside this skill's repository. Confirm one local checkout
  and branch or one private Git URL and existing branch shared by all runners.
  A remote grants no permission to push. Include any needed approval to create
  the home or install the shared hook in the same request.
- **Start.** Confirm one concrete invocation with the machine, account,
  agent, working directory and timing. If no trigger was specified, propose
  starting on demand. For manual-only use, skip automation work. Include
  [requested automation](#only-for-requested-automatic-starts) in the same
  plan. Never substitute manual use for requested automation.

Use the template's trial and pacing, `MEMORY.md` in the loop folder and a
tentative measure if one is obvious. Leave unknown facts pending. Silence
never grants permission, accepts risk or settles a question.

For "keep the setup guide accurate", suppose only contact is missing.

> The first trial will compare one documented command with the project
> instructions and propose a correction. How should the loop reach you
> with questions and recognize your reply?

### Write and verify the starting point

1. Once the owner agrees, follow **Saving state** in
   [run-steps.md](references/run-steps.md) before editing and when saving,
   including on updates. For incompatible writers, agree on a separate
   clone and branch or a coordinated upgrade. Never edit a loop with an
   outstanding claim. Set up the approved home and hook as described in
   [loop-template.md](references/loop-template.md).
2. Check [memory](#choose-the-memory) and **Undo** for the places the first
   run may write. Verify history or a backup. Undo the claim and result together
   to avoid restoring a stale claim. Preserve intervening work. If there is
   no undo, explain the possible loss and offer a fix. Exclude that place
   until the owner chooses a fix or explicitly accepts that risk. If it is
   essential for state, this blocks setup. General approval is insufficient.
3. Fill the template in one folder. The owner controls `SKILL.md`. Record
   each new start there as `pending`. Copy the run steps unchanged
   to `RUN.md`. The loop maintains `LOOP.md`, `STATUS.md`, its memory and
   any later `checks/`. Give **Next** one concrete step. Record deferred
   decisions in memory with the step that needs them. Commit the agreed files
   with `OWNER_OK=1` and link the folder into the runner's skills directory.
4. Check the link, exact `RUN.md` copy, filled fields and access to the first
   source. Test the invocation with a report-only request and verify the seven
   lines at `#0` (the current run on updates). Reuse an actual exchange for
   contact. Test a new route only with permission.
   - For a local manual start, the setup lock, commit and memory readback
     count if performed as that runner in its actual environment. Otherwise
     verify lock, commit, memory access and release there on disposable data.
     Reuse current evidence for an unchanged home and runner.
   - For a new or changed hook, test that it blocks `SKILL.md` and allows
     `LOOP.md`. Test unfamiliar recovery procedures on disposable data.
   - For shared state, verify claims, exclusion of a second runner, save
     and release on disposable data from each runner before it can work.
5. Mark a manual start `manual` only after its checks pass, using the approved
   commit procedure. Keep failed or untested starts `pending`. Complete the
   relevant sections below for requested automatic starts or transfers.
   Report the folder, material assumptions, how to start, pause and stop,
   and what the first run will establish. Give the tested manual
   invocation if applicable. For each start, report readiness or the blocker,
   who can fix it and the next check. Never run the loop during setup.

### Only for requested automatic starts

- Propose one plan using the actual launcher. Include the runner, command
  or prompt and the timer's first start, frequency and time zone, the event
  source and filters or the upstream job and outcome. Propose runs no more
  often than the measure or its sources change.
- Agree on a shared limit across triggers, a base wait for slowdowns, how
  to recognize duplicates and prove the last start, and who skips, combines
  or retries early, repeated, overlapping or missed requests. Offer supported
  defaults together. Ask separately only where the choice changes coverage.
- Trace an existing trigger and reuse it if it matches. Get explicit
  permission to configure, enable and test a specific trigger. Approval of
  a plan alone never authorizes enabling it. If the owner will connect it,
  give exact instructions. Keep the prompt to the loop name and trigger.
- Verify access, claims, exclusion of a second runner, save and release with
  disposable inputs from each intended runner under its actual identity,
  environment and directory without interactive approvals. Test only the
  sources, checks and authorized publication needed for its first duty.
- While `pending`, test harmless delivery through the actual trigger. Verify
  receipt by the intended agent in the right skill and workspace, distinct
  from an owner request. Test filters and limits with disposable inputs.
  Read back the enabled job, command, identity, timing or filters and next
  due time or event. Make real starts eligible only after setup.
- Only after these checks pass, record `verified` with dated evidence in
  the owner's part using the approved commit procedure. Otherwise keep that
  start `pending`. Record the blocker, who can fix it and the next check.
  Disable new triggers where authorized. Report anything live or uncertain,
  when and where to expect each start and how to check delivery.

### Only for overlapping work or a takeover

Separate the duties in **Focus** and propose any matching change to the
other loop or job. Never change it silently. For a replacement, record the
old job, duty and agreed transfer in **Shares with**. Carry over its decisions
and lessons safely. Leave the old job responsible while the new loop proposes
steps.

Before the agreed switch, verify the replacement can perform the duty at the
next agreed time or event. Check the trigger, tests, access, permissions
(including publication), first-step approval or explicit trial waiver and
absence of a blocking pause or claim. Verify both jobs' responsibilities
afterward and leave other duties intact. A coverage gap needs explicit owner
acceptance and grants no permission to act. For a pending switch, report who
still covers the duty, what blocks it and how to finish.

## Choose the memory

Use `MEMORY.md` unless the owner chose another store or the default cannot
work. Only then discuss alternatives. Apply these checks to the chosen store.

| Memory | Choose it when | Watch out for |
| --- | --- | --- |
| `MEMORY.md` in the loop's folder | Default | It grows, so keep to the size limit |
| Several Markdown files | The loop collects a lot of history or references | Read only a short current file on every run |
| Obsidian vault | The owner wants to read, link or edit it there | Follow the vault's own rules. It works only where the vault is |
| SQLite | There are many similar records to look up or count | Changes are hard to review, so save a copy before each run |
| GitHub file or issue | The loop runs on another machine | Other people and agents can write there too |

1. The loop can read and write it, and its own folder, from where it will run.
2. No other loop writes to the same file, folder or table.
3. A bad run can be undone, with version history or a backup that you have seen.
4. The part read on every run has a size limit that a command can measure.
5. The owner can read the direction and their own decisions in it.
6. It holds no passwords, keys or other secrets, only where they are kept.

Reject a choice that fails 1, 2 or 6. Apply **Undo** to 3. For 4 or 5,
warn the owner and record their choice.

## Change or update a loop

Read the installed `SKILL.md` and `RUN.md` together. Reuse settled choices
and preserve stricter owner rules, including who may edit `SKILL.md`.
Wait for outstanding runs to finish, confirm any missing state location
and follow **Saving state** in the new run steps.
Keep incompatible writers off the checkout and branch until all are ready.
Verify each runner's links, state location and hook before restarting it.

For **every new, changed or pending start**, check the installed runner
before connecting, enabling or testing it. It must reject pending work
and handle the relevant report or delivery test without claiming a run.
Otherwise keep that start offline pending an owner-approved upgrade.
Confirm missing launch details and repeat the relevant start checks.
Stage replacements separately. Keep old coverage until the approved
switch, prevent duplicate starts and verify only the agreed job changed.

- **The owner changes their part,** such as the goal, limits, contact or memory:
  show the new text, edit `SKILL.md` once they agree, and commit with
  `OWNER_OK=1`. Remove what no longer applies from the other files and the
  triggers with the owner's approval. Verify a new memory before migration.
  Apply **Undo** to new destinations before writing.
- **The goal or measure changes.** Preserve the run number and history.
  Separate earlier readings and check evidence from the new goal. Carry
  over any confirmed new measure or baseline. Defer missing readings and
  proofs only if the installed `RUN.md` supports it. For a deferred baseline,
  point **Baseline** to `LOOP.md`, reset its entry and show `unmeasured`
  until the first reading. Otherwise record a dated baseline and prove the
  relevant checks before switching, as in **Measure the goal** in the new
  run steps.
- **This skill has newer run steps:** update a loop only when the owner asks.
  Show the differences in `RUN.md`. Check the installed owner's rules,
  **Focus**, **Undo** and **How runs start** for compatibility. Add any
  missing approved state location and start details. Verify each start
  before marking it ready. Undo new results with their claims
  and keep the old procedure for runs without claims. Test both on
  disposable data. Get approval for all required edits before switching. Commit
  the exact new `RUN.md` and any approved `SKILL.md` changes together with
  `OWNER_OK=1`. Leave `LOOP.md`, `STATUS.md` and memory untouched.
