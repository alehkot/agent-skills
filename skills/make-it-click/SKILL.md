---
name: make-it-click
description: >-
  Make an explainer that someone can watch, listen to, click through or read on
  their own and come away understanding: how a codebase or system works, what a
  change does and why, a design, a document or a concept. Keeps to two or three
  ideas, follows one real case, never relies on one sense, and plans for autistic
  viewers and for people who see or hear little or nothing. Use when the user asks
  for an explainer, an explanatory video, a visual or interactive walkthrough, or
  something that explains the subject to others or to a reviewer so that they get it
  quickly.
  Covers any medium the host can make. Not for answering a question in the
  conversation, tutoring, reference documentation, a pull request description,
  promotional video, or a single chart or diagram.
---

# Make It Click

Make something a person can take in without you and then explain to a friend. You
know the subject and the conversation behind it. The viewer knows neither. An
explainer fails when it forgets that, or when it shows everything.

"Viewer" means whoever watches, listens to, clicks through or reads the piece. Some
viewers are autistic, and some see or hear little or nothing. Plan for them from the
start, in the one piece that everyone gets.

What the user says about audience, medium, length or depth comes first. The rest of
this skill fills in what they leave open. Assume something reasonable instead of
asking, and name it when you deliver.

## Choose what should stick

- **The viewer.** Unless the user says otherwise, they have no context, go through
  the piece once and quickly, and cannot ask you anything.
- **What they can do afterwards**, such as approve a change, find where to make an
  edit, or predict what happens when a step fails.
- **Two or three ideas** that get them there, each in a sentence you would say to a
  friend. Leave the rest out, or keep it closed until the viewer opens it.
- **About two minutes** to take in, or about 300 spoken words, not counting what
  starts closed. If it runs longer, cut something instead of speeding it up.

## Get the facts from the source

Read the code, document or data itself, and show real input and output. Run code only
where it cannot change real data or unsaved work, contact anyone or cost money. Use a
separate copy for an older version. If you did not run it, say so.

Give a reason for a decision only if a source records it; otherwise say that none is
recorded. Mark what you simplified or made up, and say where each main point can be
checked.

## Tell it through one real case

- **Open with what it covers and how long it takes.** Then say why it matters: the
  problem, in a situation the viewer can picture.
- **Follow one small case from start to finish**: a request, a record, a sentence,
  a bug. Show what each step does to it. For a change, run the same case before and
  after.
- **Talk the way you would to a friend**, in short sentences, one new thing at a
  time. Keep the real terms the viewer will meet later, and explain each one when
  the case reaches it.
- **Mean exactly what you say.** Leave out idioms, sarcasm and hints, and explain any
  comparison. Save memorable lines for a few big moments, and keep them literally
  true.
- **End on the main idea**, not on a list of everything covered. Say in one line what
  the piece leaves out, so nobody takes two ideas for the whole system.

## Do not rely on one sense

Whatever is shown is also put into words, and whatever is heard can also be seen.
Text that software can read aloud covers both.

- **Say what the picture shows** while it shows it: "the second copy disappears", not
  "watch this". Say any name or number they need that would otherwise appear only
  on screen. Describe a diagram as a whole, because its labels read one by one explain
  little.
- **Caption the speech**, and any sound that carries meaning. Captions are on from the
  start.
- **Add a label or a shape** wherever color, position or movement carries a point.
- **Give the whole piece as text too**, with the pictures described, and say in the
  piece where to find it. Some people find pictures distracting and would rather read.

## Keep it calm and predictable

Surprises and too much at once can make a piece stressful or hard to follow,
especially for some autistic viewers.

- **Show where they are.** Mark each new part and how much is left. Keep one name, one
  place and one color for the same thing.
- **Move one thing at a time.** Nothing flashes or jumps, no sound is sudden, and no
  music plays under speech. Use a few soft colors, with strong contrast for text.
- **Leave the viewer in control.** Nothing starts by itself. They can pause, go back,
  and turn off sound or motion. Every control works without a mouse and says what it
  will do.

When two people's needs conflict, let the viewer choose.

## Fit the medium to the idea

Use the medium the user asked for. Otherwise pick the lightest one that shows the
idea: motion when something changes over time, controls when the answer depends on
what the viewer tries, a still page or plain text when neither is true. Add a picture
to a text where it helps, because some people understand pictures better than words.

- **When the piece sets the pace**, give one place to look at a time. Keep words up
  long enough to read aloud once, calmly, and pause after each idea.
- **When the viewer sets the pace**, make the main point clear before they touch
  anything. If there are controls, let them change the one thing that matters and see
  what happens.
- **When people will question it**, as in a code review, what matters is what is
  different and what it costs, so say that right after the opening. Then give the
  decisions and alternatives that are on record, and show where to look most closely.

Build it with whatever the host offers, including its own production skill for that
medium. That skill decides how the piece is made; this one decides what it says and
how it reaches people. If the medium cannot be made here, say so and finish the
closest thing you can.

## Check it as the viewer

1. **Go through the finished piece**, not its source, from start to end at normal
   speed. Look between the steps too, and use every control. Fix text that is cut
   off, too small or gone too soon.
2. **Try each sense alone** on two viewers new to the subject, such as fresh agents.
   Give one only the words, in the order they are heard or read aloud. Give the other
   only what can be seen, with the sound off. If the piece is only text, one viewer is
   enough. Ask each what the piece is about, what its main ideas are, and what they
   could not explain to a friend. Do not ask whether it is clear: a yes does not show
   what they understood.
3. **Compare their answers with your two or three ideas.** If an idea depends on a word
   they could not explain, explain it, reword it or take it out; that alone needs no
   new viewer. If an idea is missing or wrong, fix the piece and try someone else who
   is new to it, at most twice. Then stop, and say what is still missed. After each
   change, repeat step 1 for what changed, including the captions and the text version.
   If nobody new is available, say so when you deliver.

This finds missing information. It does not show how the piece feels to an autistic,
blind or deaf person, so do not call it accessible because it passed.

## Deliver it and stay ready for questions

Say where the piece is, what it leaves out, what you assumed and what you could not
check. Keep the editable source and your notes on the facts, so that a question about
a tradeoff gets a straight answer and a correction changes one part.

Keep secrets and private details out of the piece. Making it does not authorize
publishing it or sending it to anyone.
