# Agent Skills

Skills for briefing and delegating work, challenging ideas, setting up ongoing
loops, making explainers, handing off execution, reviewing completed work, and
designing or auditing AI-agent evaluations. Each skill works alone in Codex, Claude,
or another agent that reads Agent Skills.

## Skills

| Skill | Use for |
| --- | --- |
| `brief-and-dispatch` | A bounded initial execution brief with observable completion, verification, and non-overlapping ownership; dispatch only when requested. |
| `challenge-me` | Persistent hard questions that expose assumptions and resolve ambiguities, with a working Markdown decision log. |
| `generate-direction-loop` | A new skill for each ongoing loop: the same run steps and status page every time, with its own goal, checks, memory, pacing, and pause and stop conditions. |
| `make-it-click` | An explainer that someone can watch, listen to, click through or read without you: two or three ideas, one real case from start to finish, nothing that relies on one sense, and a check by someone new to the subject. |
| `handoff` | A paste-ready execution prompt for a fresh agent, preserving compacted context, pitfalls, verification, and the restart point. |
| `review-loop` | Review, repair, and re-review until no findings at the selected severity remain, within a bounded review budget. |
| `agent-evals` | Design or review AI-agent evaluations using an evidence-based rubric for purpose, coverage, references, discrimination, realism, measurement integrity, and proportionality. |

Use each skill independently. All required instructions and reference files are
included in its directory.

## Brief a task before delegating

```text
Use $brief-and-dispatch to plan the dashboard speed investigation. Inspect the
existing benchmark first. Return a brief only: what would establish a useful
improvement, the smallest justified slice, checks, boundaries, and ownership.
```

The skill distinguishes initial assignments from `handoff` continuation prompts,
and reuses `review-loop` when available rather than duplicating its review process.
A plan does not launch workers or authorize publication.
[Behavioral probes](evals/brief-and-dispatch.md) cover discovery, shared interfaces,
verification gaps, no-change outcomes, and proportional handling of simple tasks.
They require separate model runs; the bundle validator does not execute them.

## Challenge an idea

```text
Use $challenge-me on this idea. Keep asking hard questions until I tell you to
stop or the overall picture is clear. Recommend answers, explain your reasoning,
and keep the decisions in a working Markdown log.

I want a personal resource finder, but I am not sure which problem it should solve.
```

The skill reads discoverable facts first, then asks one difficult question or up
to three independent questions per round. There is no default interview round or
time limit; explicit user limits are honored and retained on resume. It follows
implications and revisits contradictions instead of stopping at the first
plausible answer. A user stop or an exhausted allowance with unresolved branches
produces a partial brief with open questions; a clear result requires the material
branches to be resolved.

When a preference is hard to describe, optional
[concrete alternatives](skills/challenge-me/references/concrete-alternatives.md)
contrast small examples without committing to a design. Preferences remain
separate from facts, and examples do not extend the interview allowance.

An explicit output path wins. In a file-based knowledge base, the skill follows
an established scratch-note or decision-log convention. Otherwise it creates a
unique directory with the OS temporary-directory facility, such as `mktemp -d`,
and keeps the log there as `decisions.md`. Ordinary repositories do not get
permanent scratch documentation by default. If writes are unavailable, the
conversation holds the log and the persistence limitation is disclosed.

## Set up an ongoing loop

```text
Use $generate-direction-loop to create a loop that keeps our setup guide accurate
for new contributors.
```

This creates a new skill for the loop. It reads the project, drafts the loop, and
asks you once about what it cannot work out. You always have to explain how the
loop should reach you, because there is no default. You also choose its memory,
such as one file, an Obsidian vault or SQLite. The skill recommends one and checks
that no other loop writes to it. If the loop would write anywhere without version
history or a backup, you have to fix that or say that you accept the risk.

Every loop follows the same [run steps](skills/generate-direction-loop/references/run-steps.md)
and shows the same [status page](skills/generate-direction-loop/references/loop-template.md#statusmd-the-status-page).
Your part of a loop (goal, limits, contact, and pause and stop conditions) is kept
apart from its own part (methods, checks and lessons), and it asks before changing
yours.

Each run reviews its own step with `review-loop` before it publishes it. Then it
looks back and complains: it notes at most two problems that slowed it down or were
found late, and what they cost. It does not fix them at once. When a problem comes
back, the next run fixes its cause, for example with an earlier check such as a
linter rule or a hook.

Start a run by naming the loop:

```text
Use $setup-guide-loop to do one run.
```

Generated loops live in a private repository of yours and work without this skill.
They use `brief-and-dispatch`, `review-loop` and `handoff` when available. A new
loop only proposes steps until you approve one, and runs are scheduled only when
you ask. A commit hook stops a loop from changing your part or the shared run
steps by mistake. The other rules are instructions to the agent, not enforced
limits.

## Make an explainer

```text
Use $make-it-click to make a short video that shows how a request moves through
this service, for someone who has never seen the code.
```

```text
Use $make-it-click to explain this pull request, so that a teammate can decide
whether to approve it.
```

Name the audience, the medium and the length if you care about them. Otherwise the skill
assumes viewers who have no context, go through the piece once and cannot ask you
anything. It picks the lightest medium that shows the idea and aims for about two
minutes. It may run your code to show real output, but only where that cannot change real
data or unsaved work, contact anyone or cost money.

It settles on two or three ideas, follows one real case from start to finish, and says
what it left out.

Every explainer is planned from the start for autistic viewers and for people who see
or hear little or nothing. What is shown is also put into words, what is heard can also
be read, and the whole piece also comes as text with the pictures described. The wording
is literal, nothing flashes, and nothing starts by itself.

The skill then goes through the finished piece as a viewer would. It asks two viewers
new to the subject, such as fresh agents, to explain it back: one gets only the words,
the other only what can be seen. A piece that is only text needs one viewer. The skill
fixes what they missed. After two repairs it stops and tells you what is still missed. It
also tells you if nobody new was available to try the piece. This finds missing
information, but it does not replace feedback from autistic, blind or deaf people.

You can ask follow-up questions or have one part changed. The skill does not publish
the piece or send it to anyone unless you ask.

## Hand off execution

```text
Use $handoff to give me a prompt for another agent to continue this work with
fresh context. Include decisions, current state, pitfalls, failed approaches,
verification results, and exactly where to restart.
```

The prompt appears in chat. Add `Save it to /tmp/export-handoff.md` to request a
file too; a save request without a destination uses a unique temporary folder.
The next agent has no conversation history and may not share the same workspace.
The prompt preserves essential decisions even if a temporary note is lost. When
unfinished changes are only local, it tells the receiving agent how to verify
that those changes are present or recover them from a verified copy, if available.
It does not launch an agent or transfer a runtime's goal object.

Attempts with unknown outcomes and operations still running are preserved as
such, with known request/job references and recovery routes. The restart checks
existing effects before repeating an operation; a timeout is not proof of failure.
This is continuation guidance, not an exactly-once execution mechanism.

## Review until the gate passes

Use the same gate for code, documents, slide decks, analyses, knowledge bases,
and other knowledge work. Choose checks that fit the artifact and task.

```text
/goal Implement the requested export change until $review-loop passes or reports a non-pass result.
```

Or use the skill directly in Claude or another runtime:

```text
Use $review-loop on the completed report. Fix confirmed medium-or-higher issues
and re-review the final result within 10 passes and 90 active minutes.
```

Defaults are medium and above (P0/P1/P2), 10 started review passes, and 90 active
minutes starting at the first review. Implementation before review is outside
that clock; reviews, repairs, checks, and waiting for them are inside it. The clock
pauses only while the run cannot act: a pending approval or decision, a usage-limit
outage, or a closed session. User overrides can change the threshold and either
bound, for example `high and above, at most 3 passes and 5 minutes`.

A fresh read-only reviewer examines the complete task result when available;
otherwise the executing agent performs a disclosed self-review. The main agent
checks findings, fixes confirmed issues, and reruns appropriate verification.
A passing result requires a clean review of the final state and current evidence
for the original acceptance criteria. Repeated unresolved issues still block.

Code, configuration, schema, and dependency reviews include
[blast-radius checks](skills/review-loop/references/blast-radius.md): trace
relevant downstream effects, identify the assumptions that determine safety,
and check them against source or execution evidence. The reviewer remains
read-only; the main agent runs probes that require writes or side effects under
the task's existing authorization. Confirmed defects, cleared risks, and missing
evidence stay distinct. These checks use the same scope, severity gate, and budget;
they add no pstack dependency or mandatory full-app run.

For checks with setup or several steps, an optional
[verification recipe](skills/review-loop/references/verification-recipe.md)
ties the actual artifact to a user path or inspection surface, preconditions,
expected and observed outcomes, side effects, and evidence retained after cleanup.
Each check records PASS, FAIL, or BLOCKED separately from the overall review
result. A plan, an
old run, or a successful exit code alone cannot establish that a changed result
works. Documents, slides, and other knowledge work can use direct inspection,
source checks, and rendered-output checks where relevant. The recipe includes
memo and slide-deck examples; simple checks need no separate recipe file.

For designs, plans and handoff prompts, an optional
[reconstruction lens](skills/review-loop/references/reconstruction-review.md)
asks the reviewer to explain the proposed behavior and its current-state
assumptions before criticizing it. This tests whether the artifact communicates
its meaning without the author's private explanation. It is not mandatory for
small code changes and adds no passes or approval stages.

For changes that introduce material choices, an optional
[decision provenance lens](skills/review-loop/references/decision-provenance.md)
checks where those choices came from, what behavior they constrain, and whether
they are justified and within the task's authority. It preserves ordinary
delegated discretion while surfacing unresolved consequential decisions. It
adds no mandatory ledger file and does not replace review of the complete change.

The review log separates requested reviewer mode from observed launch, source
access and completion evidence. Fresh conversation context does not imply an
isolated filesystem or memory. Unavailable native traces are disclosed, not
invented; a failed required read or incomplete review cannot count as clean.

Every pass counts, including failed ones and the final clean one; several reviewers
who split one review make one pass. A fix after pass ten cannot pass without an
authorized extra review. At either limit the skill reports **not passed**, preserves
the log and restart action, and does no more review work without an explicit
extension. Asking it to fix the remaining findings counts as one: 10 more passes and
90 more minutes. A fresh session or handoff does not reset the budget. The skill
checks the clock and bounds tool calls where supported; it is not a process
supervisor or a global runtime hook.

## Design or review agent evaluations

Use design mode to turn a decision and task requirements into concrete cases,
expected outcomes, and checks:

```text
Use $agent-evals to design evaluations for our document-search assistant.
We want to know whether a new prompt improves answers grounded in the supplied
documents. Define cases, acceptable answers, graders, and a comparison with the
current prompt. Identify missing evidence before making a release claim.
```

Use review mode to examine an existing evaluation and the conclusions drawn from
its results:

```text
Use $agent-evals to review these test cases, graders, and saved agent results.
Check the expected answers, coverage, and conclusions against the requirements.
Report supported defects or a supported clean assessment. Explain the repairs
needed and which saved results would need regrading or new execution.
```

Both modes use the same seven-criterion rubric. Design produces an evaluation
specification with concrete inputs and expected outcomes; review produces findings
with source evidence, consequences, and precise repairs. Missing evidence remains
explicit, and critical defects cannot be hidden by favorable ratings elsewhere.

Evaluation quality, execution status, and candidate outcomes are reported
separately. A sound evaluation can expose a failing agent. Proposed checks are
not reported as executed, and rubric ratings are not pass rates or release approval.

## Installing

Preview the published bundle:

```bash
npx skills add https://github.com/alehkot/agent-skills --list
```

Install all skills for a runtime, or select one independently:

```bash
npx skills add https://github.com/alehkot/agent-skills -g -a codex --skill '*' -y
npx skills add https://github.com/alehkot/agent-skills -g -a claude-code --skill '*' -y
npx skills add https://github.com/alehkot/agent-skills -g -a codex --skill challenge-me
```

From the current local checkout, substitute `.` for the URL:

```bash
npx skills add . --list
npx skills add . -g -a codex --skill '*' -y
npx skills add . -g -a claude-code --skill '*' -y
```

Omit `-g` to install for the current project. The CLI uses `claude-code` as the
agent identifier for Claude Code. Refresh or restart your agent after installing.

Inspect or update installed skills:

```bash
npx skills list -g
npx skills update
```

## Check a checkout

The bundle checker requires Python 3.11 or newer and Git, with no Python packages
to install:

```bash
python3 scripts/validate_public.py
python3 scripts/test_validate_public.py
```

It checks the tracked file inventory, skill metadata, and bundled inline Markdown
links, including quoted link titles, ATX-heading fragments, and paths with escaped
or balanced parentheses (up to three nested levels in a bare destination).
Local destinations must be tracked bundle files; links within a skill must stay
in that standalone skill. SKILL.md frontmatter is metadata, not Markdown: its text cannot supply
body links or heading anchors. Fenced examples, same-line code spans, and
[top-level HTML comment blocks](https://spec.commonmark.org/0.31.2/#html-blocks)
do not supply live links. Fenced examples and those comment blocks also do not
supply heading anchors. The checker handles the bundle's Markdown conventions,
not all CommonMark syntax (such as reference-style links, inline HTML comments,
HTML links, or Setext headings). The regression
tests run with the same standard-library-only requirements.
It also requires each skill's bundled `LICENSE` to match the repository license
exactly, so the copyright and permission notice survives a standalone install.

For `SKILL.md` frontmatter, the checker recognizes the entire header using a
small repository convention: exactly one unquoted `name` and `description` field,
with `name: <directory-name>`. Descriptions use either `>-` followed by a single
paragraph of nonblank lines indented exactly two spaces, or a single-line
JSON-compatible double-quoted string. Folded lines join with one space; decoded
descriptions must be nonblank, 1–1024 characters, and contain no controls or
Unicode line/paragraph separators. Field order, blank lines, and whole-line
column-zero comments outside the folded paragraph may vary. Comments within a folded
paragraph are literal description text. Unsupported YAML forms (including plain
or single-quoted descriptions, other block styles, and quoted keys) are rejected;
this is not a general YAML parser. Extend the checker and tests before changing
that convention. All published skill descriptions use the folded form.

For `agents/openai.yaml`, this bundle uses a deliberately small format: one
`interface:` mapping containing exactly `display_name`, `short_description`, and
`default_prompt`, each indented two spaces with a nonblank, single-line
JSON-compatible double-quoted string. Blank lines, whole-line comments, and any
field order are allowed. The decoded default prompt must name its own `$skill-name`
as a complete token; a mention in another field or a longer skill name does not
count. Duplicate fields, invalid escapes, control characters, and raw Unicode
line/paragraph separators are rejected. Blank/comment indentation uses spaces or
tabs; other Unicode whitespace is not silently discarded.
This is a repository convention, not the full Codex/YAML schema. Extend the
checker and its tests before adding other metadata fields or YAML forms.
A clean check confirms these structural properties; it does not measure an
agent's behavior or guarantee task outcomes.

Targeted synthetic [handoff recovery cases](evals/handoff-recovery.md) cover
uncertain outcomes, running work, supported retries, and ordinary continuation.
They are manual behavioral fixtures with expected observations, not tests run by
the bundle checker. Use isolated fresh sessions and retain the generated prompts
when evaluating them; passing structural checks alone does not pass these cases.

[Challenge-me interview-limit cases](evals/challenge-me-limits.md) cover explicit
round/time limits and continuation controls. They are also manual behavioral
fixtures, not automated checks of agent behavior.

[Review-loop blast-radius cases](evals/review-loop-blast-radius.md) cover downstream
contracts, evidence limits, read-only reviewers, clean changes, and review-budget
boundaries, including pauses, split reviews and extensions. These self-contained
manual decision probes include synthetic source and prior-run evidence; they do not
measure tool execution.

[Agent-evals model replay cases](evals/agent-evals-model-replay.md) distinguish
model counterexamples, observed implementation failures, inconclusive replay and
bounded or unchecked properties, with terminal-state and stateless controls.
They are manual behavioral probes, not execution by the bundle validator.

[Review reconstruction and evidence cases](evals/review-loop-reconstruction.md)
cover ambiguous and clean artifacts, reviewer mistakes, access failures, context
claims and unchanged budget boundaries. They are manual behavioral fixtures;
structural validation alone does not demonstrate better reviews.

[Decision provenance cases](evals/review-loop-decisions.md) distinguish hidden
policy choices, delegated discretion, technical defects, changed evidence and
clean work. [Concrete-alternative cases](evals/challenge-me-alternatives.md)
cover preference contrasts, factual unknowns, fair comparisons and interview
limits. These are manual reasoning fixtures, not model-performance measurements;
the automated checks validate their packaging and reference links only.

## License

MIT. See [LICENSE](LICENSE). Each skill includes an unchanged copy of this
license for standalone distribution. Keep every skill's copy synchronized when
updating the repository license.
