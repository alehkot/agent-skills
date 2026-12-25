---
name: review-loop
description: >-
  Review completed work, fix confirmed issues, and repeat until a severity-based
  completion gate passes or the review budget is exhausted. Use for iterative
  self-review, a final quality gate, or a goal that must finish with no medium or
  higher issues. Defaults to 10 review passes and 90 active minutes, with user
  overrides. Supports code, documents, slides, analyses, knowledge bases, and other
  knowledge work; uses a fresh reviewer when available. Code reviews include
  blast-radius checks of downstream effects and the assumptions that make a change
  safe.
---

# Review Loop

Make completion depend on reviewed, verified work. This skill orchestrates a
bounded review-and-repair process; it installs no hooks or background services.

## Establish the gate

When included in the original task, record the gate before execution, then do
the authorized work. Start the review clock only when the first review begins.
For an already completed artifact, begin there. Read applicable instructions,
the task's acceptance criteria, and the current artifact before fixing scope.

Defaults: **medium and above**, **10 started review passes**, **90 active
minutes** from the first pass. Reviews, repairs, checks, and waiting for them all
count. Pause the clock only while the run cannot act: a pending approval or
decision, a usage-limit outage, or a closed session. Log each pause's start and
end, and move the deadline by its length unless the user set a fixed end time. If
a pause's start was not logged, use the last recorded activity. Honor explicit
user overrides and record them. Do not silently remove a bound; ambiguous
overrides need clarification. The earlier limit stops review work.

Read [review-protocol.md](references/review-protocol.md) for severity definitions,
the review log, reviewer instructions, budget handling, and result shape.
Keep a Markdown review log at the user's requested path. Otherwise create a
private, unique directory for it in the project's git-ignored scratch folder, if it
has one, or in the OS temporary directory, which may be cleared between sessions.
Announce it. Preserve existing log state on resume; new turns, compaction, and
handoffs do not reset the clock or counters.

Fix the review scope to the whole requested result and its relevant context.
For code, record the task baseline and include staged, unstaged, and relevant
untracked work; do not use only the latest commit or last repair diff. For
documents, slides, and other knowledge work, identify the complete changed
artifacts, intended audience and purpose, and source obligations. Protect
unrelated changes.

For changes to code, configuration, schemas, or dependencies, read
[blast-radius.md](references/blast-radius.md) and include it in the reviewer
brief. Use it to trace relevant effects beyond the changed lines and identify
decisive checks within the same review scope and budget.

When verification needs setup, several actions, or evidence carried across
repairs, optionally use [verification-recipe.md](references/verification-recipe.md).
It binds a check to the artifact actually exercised or inspected, its user path
or inspection surface, observed outcomes and side effects, and retained evidence.
A short inspection can stay inline in the review log. A recipe is a plan, not
proof or a new review budget.

For design documents, plans, or handoff prompts whose self-contained meaning
matters, optionally use [reconstruction-review.md](references/reconstruction-review.md).
A reviewer first reconstructs the intended behavior from the artifact before
criticizing it. Use this lens within the existing pass and budget, not for every
small code change or as an extra approval stage.

When the change fills material gaps in the request, optionally use
[decision-provenance.md](references/decision-provenance.md) to distinguish
requirements, delegated choices, existing behavior and unresolved decisions.
Check technical merit separately from permission within the same review pass;
a ledger cannot replace diff review or authorize a consequential choice.

## Review, reconcile, repair

1. Read the log and actual clock. Before starting a pass, check both limits,
   increment the started-pass count, and persist it. Failed or interrupted
   reviewer attempts consume a pass too.
2. Use a **fresh-context, read-only reviewer** when the runtime permits it. Give
   it the task contract, scope/baseline, applicable instructions, and access to
   the artifacts and evidence; do not fork the author's conversation or feed
   it a defense of the implementation. The reviewer must not edit or delegate.
   If unavailable, perform an explicit self-review and disclose the fallback.
   If several reviewers split the scope, check before launch that every changed
   file, or every commit if they split by commit, is in at least one brief.
   Do not call an external model/provider without applicable authorization.
   Record requested reviewer mode separately from observed launch, access and
   completion evidence, following the review protocol. Do not infer isolation
   or successful source reads from the reviewer label or a requested tool call.
3. Review the whole scope using artifact-appropriate concerns: requirements,
   correctness, source grounding, reasoning, completeness, audience and purpose,
   and relevant failure paths or regressions. When readability or layout matters,
   inspect the actual rendered result; source text alone cannot establish them.
   Do not invent absent features or demand findings. Require location, impact,
   and evidence tied to a violated requirement or established behavior for each
   issue. Missing necessary evidence is a limitation, not a clean review.
4. Verify findings against the artifacts. Record confirmed issues, demonstrated
   false positives, and unresolved claims separately. Maintain stable finding
   IDs so a repeated unresolved issue cannot disappear as "nothing new." If the
   reviewer relied on incomplete or incorrect task context, correct the brief
   and reassess the finding before changing the artifact. A finding disproved
   this way is a demonstrated false positive. The rest of that pass rests on
   the same context, so reassess the whole scope under the corrected brief in
   the next counted pass before PASS; a corrected brief is not a blocker.
   Reconciliation is not a review pass; recorded passes and elapsed time stay
   as they are.
5. Fix confirmed findings at or above the threshold within the authorized
   scope, then run appropriate verification. When a round repeats the last
   round's kind of finding, fix the shared cause once, or remove the claim the
   evidence cannot support, before another pass. Report lower-severity suggestions
   without default polishing loops. New product decisions or external actions
   still need the authorization required by the task; stop blocked work while
   completing independent authorized work within the budget.
6. Review the updated whole result again. Any repair after the last review
   invalidates that review as final proof. The clean final pass also counts
   toward the limit. Never add an uncounted "quick final check" as pass eleven.

Check remaining time before every review, repair, and verification operation;
use timeouts bounded by the remaining allowance when supported. Stop scheduling
work at the deadline. Cancel owned review/check processes safely when possible;
if an uninterruptible operation returns late, record the overrun and do not pass.
Perform only necessary safe shutdown and status recording after the limit.

## Pass or stop

Return **PASS** only when all of these hold within the budget:

- The original acceptance criteria are satisfied with current evidence.
- A completed review covers the final state of the entire agreed scope.
- No confirmed or unresolved finding at or above the threshold remains.
- Required checks pass on that state; missing checks or evidence are not passes.

Repeated issues, accepted-but-unfixed medium issues, and dismissed findings
without evidence still block. Do not lower severity, weaken tests, narrow the
scope, or count an author's confidence as proof. A user-authorized change to
the criterion must be recorded as a changed criterion, not success on the old one.

If either limit is reached without a pass, return **LIMIT_REACHED — not passed**
with remaining findings, unverified repairs, and restart instructions. Do not
automatically ask for an extension or restart the loop. Further review requires
the user's explicit extension; a request to fix the remaining findings counts as
one. If a missing permission, decision, or environment prevents progress, return
**BLOCKED — not passed**. On a user stop, return **STOPPED — not passed** and
preserve the checkpoint.

These are review results, not host goal lifecycle states. When running inside
an existing `/goal`, do not create a nested goal, mark an unmet goal complete,
or pause/cancel it without the required user instruction. Follow the host's
lifecycle rules. An automatic continuation after a terminal non-pass must read
and honor that result without spending another review budget.

Finish with the result, scope, threshold, actual time/passes used, findings,
verification evidence, reviewer mode, log path, and next action. Calculate elapsed
time from the recorded start to the current or reported completion time, including
overruns, and active time by subtracting logged pauses; report both separately
from the allowed duration. Even in a short result, retain supplied remaining time
separately from an exhausted pass count.
A pass states the review's scope and, for each cited check, what it exercised
and what it left unexercised. It is not a claim that no defect or risk remains.
