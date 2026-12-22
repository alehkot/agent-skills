# Review evidence and accounting

## Contents

- [Severity](#severity)
- [Persistent review log](#persistent-review-log)
- [Reviewer evidence](#reviewer-evidence)
- [Fresh reviewer prompt](#fresh-reviewer-prompt)
- [Result](#result)


## Severity

Use impact under the task's actual requirements and environment. The following
mapping is this skill's convention, not an assumption about another tool's labels.

| Severity | Priority alias | Meaning |
| --- | --- | --- |
| Critical | P0 | Fundamental failure or immediate serious harm, such as destructive data loss or exposed credentials. |
| High | P1 | A core requirement fails or a substantial security, privacy, or reliability defect blocks the intended use. |
| Medium | P2 | A concrete, consequential error, missing requirement, or supported failure path needs correction before this task is complete. |
| Low | P3 | A minor issue or improvement that does not materially prevent the agreed outcome. |

"Medium and above" means P0, P1, and P2, not numerically larger priority values.
Style preferences and speculative future requirements are not medium defects.
For source-based writing, a materially unsupported claim can be medium or higher;
code is not required for the rubric to apply. Explain severity through impact.

## Persistent review log

Keep a compact current state plus an append-only record of passes and changes:

```markdown
# Review: <task>
Run: <stable local identifier>
Scope: <full task, artifact paths, baseline/revision and acceptance criteria>
Threshold: medium and above
Limits: 10 started passes; 90 active minutes
Started: <timestamp with timezone, set immediately before first review>
Deadline: <absolute timestamp, Started plus the allowance; moved only by a logged pause or extension>
Pauses: <start, end and cause of each, or none>
Passes started: 0
Status: ready | running | PASS | LIMIT_REACHED | BLOCKED | STOPPED
Reviewer mode: observed fresh-context | self-review fallback | unknown, with reason
Requested reviewer mode: <fresh-context or self-review>
Reviewer evidence: <observed launch/settings, source access, completion; limits>
Latest reviewed state: <revision or identifiable artifact state>
Verification: <check records or optional recipe path; state exercised and evidence>

## Findings
| ID | Severity | Location and evidence | Disposition | Closure evidence |
| --- | --- | --- | --- | --- |

## Pass history
- <pass, start/end times, reviewed state, result, relevant coverage and limits>
- <repair, checks and outcomes; note that the final state needs another review>

## Overrides and restart
- <explicit user override, old/new limits or criterion, when it was supplied>
- <remaining findings, incomplete verification, next action and required input>
```

Use actual clock readings, not an estimate of model tokens. Start time and pass
count belong to the run, not the conversation. A pass is one review of the whole
scope, by one reviewer or by several who split it. Record it before launch; it
counts even if it times out. A retry or a partial review counts as another pass,
and a partial review cannot support PASS.
Only the orchestrator writes this log. Preserve prior evidence when correcting it.
For code reviews, include relevant consumers, decisive assumptions, and confirmed,
cleared, or unresolved consequences in the coverage and verification records.

A pass admitted before the limit may finish within the remaining allowance.
Reaching pass ten prevents pass eleven; pass ten can still yield PASS if the
clean review and all required checks finish before the deadline. If pass ten
finds issues, fixes alone cannot satisfy the mandatory subsequent clean review.
Return LIMIT_REACHED, listing any repairs not yet re-reviewed. A result arriving
at or after the deadline is too late to establish a within-budget pass.
Retain late reviews and checks as dated evidence for a future authorized
continuation; separate their findings from the missed-budget result.

On explicit extension, retain Started and used passes, and log the wait since the
stopped result as a pause. Translate "five more passes" into a new total cap of
used passes plus five; "ten more minutes" into a deadline ten minutes from the
actual extension time, without adding the wait again. A request to fix the
remaining findings without a stated limit adds one default allowance, counted the
same way: used passes plus ten, and 90 minutes from that request. Say so before
continuing. A replacement total budget is measured from the original start. Record
the user's wording and effective new deadline/cap; never reset historical usage.
Recheck both limits.

If an active log or its timing evidence is missing or corrupt, do not invent a
fresh zero budget. Recover from reliable artifacts or return BLOCKED with the
missing evidence. If writing is prohibited, keep the same accounting in the
conversation and disclose it; if reliable accounting cannot be maintained, stop.

## Reviewer evidence

Record what was requested and what the runtime actually exposed separately.
For a fresh reviewer, retain the available launch identity and context setting,
its completed result, and evidence of access to the required artifacts. A request
for fresh context is not proof that the host honored it. A launch with an explicit
no-history setting supports that boundary, not isolation from shared files,
configured memory, or project instructions. Do not retrieve unrelated history or
memory to fill gaps in the artifact, and do not bypass required instructions.

Where native tool records are exposed, check matching successful, nonempty read
results for the material needed by the review, not just requested paths or the
reviewer's claim to have read them. A partial result establishes only its visible
coverage. Failed reads, a wrong revision, and omitted required material cannot
establish a complete review. A launched or timed-out reviewer is not a completed
reviewer with no findings.

When native records are unavailable, say which evidence is reviewer-reported and
which is observed; do not invent traces or equate their absence with a failed
read. Use the available artifact-grounded findings and the ordinary completeness
gate. Missing evidence necessary to assess the result blocks PASS; missing host
metadata alone need not. If fresh context cannot be established, label that mode
unknown or use the disclosed self-review fallback; never label it independent.
Self-review must still cover the same scope and evidence within the same budget.

## Fresh reviewer prompt

Supply real task data in this shape, without importing the author's rationale:

```text
Review the complete task result against the supplied requirements and evidence.
You are read-only: do not edit files, run modifying commands, or spawn agents.
Do not load the review-loop skill; this brief and the references it names replace it.
Read applicable instructions and enough source context to assess the whole scope.
For knowledge work, check source grounding, reasoning, completeness, and fit for
the intended audience and purpose. Inspect the actual rendered result for
readability and layout when relevant; do not infer these from source text alone.
For code, configuration, schema, or dependency changes, follow the supplied
blast-radius guidance. Trace relevant downstream effects and check the evidence
for decisive assumptions. Return any probe that requires writes or side effects
to the main agent as a proposed check, not an executed result.

Task and acceptance criteria: <user requirements and accepted decisions>
Scope and baseline: <all relevant changes/artifacts, not only the last fix>
Sources and checks: <paths and commands; verify their meaning and current results>
Optional reconstruction lens: <skill-local reconstruction-review.md, when relevant>
Optional decision lens: <skill-local decision-provenance.md, when the change fills
gaps in the request>
Code-impact guidance, when applicable: <skill-local blast-radius.md path>
Verification records, if used: <planned vs executed checks, artifact identity,
observations, retained evidence, and gaps; not just verdict labels>
Severity threshold: <effective threshold and definitions>
Time available: <remaining allowance; stop before it expires>

Return findings with a stable description, severity, location, consequence,
the requirement or established behavior at issue, evidence, and required correction.
Separate demonstrated defects from unresolved
risks. Report covered scope and missing evidence. If there are no actionable
findings, say so; do not invent issues to satisfy the review request.
```

The main agent independently reconciles the findings. Closure of a confirmed
issue requires a verified repair or evidence that disproves the finding.
Distinguish a defect in the artifact from a mistaken requirement or missing
reviewer context. Resolve source conflicts against the task's actual authority;
ask about an unresolved policy choice rather than inventing one. Use a small
reproducer or source counterexample when it can decide a disputed factual claim.
An unresolved relevant risk cannot be erased by renaming it an assumption.
When the original reviewer is unavailable, a self-review may satisfy this
skill's gate if equally complete, but never label it independent or fresh-context.

## Result

```text
Status: PASS | LIMIT_REACHED — not passed | BLOCKED — not passed | STOPPED — not passed
Scope: <task and actual final artifact state covered>
Threshold: <effective severity threshold>
Budget: <started passes/cap, active and elapsed time, pauses, deadline, and overrides>
Findings: <open blockers, closed issues with evidence, and lower-severity notes>
Verification: <actual commands/source checks, outcomes and what each covered; missing evidence>
Reviewer evidence: <requested and observed mode, actual access/completion, limits>
Review log: <actual path or conversation-only limitation>
Next: <none for a pass, otherwise concrete restart action and necessary input>
```

An extension is optional and user initiated. The final report should make it
possible without pretending the old criterion passed. A failed verifier, a
partial review, or a review that cannot access required evidence has a non-pass
result even if no new issues were discovered.

Report only the observed reviewer mode. If a supplied checkpoint omits it,
label it unknown; do not infer fresh or independent context from the default
workflow. Keep reviewer activity separate from verification process activity.
