---
name: yt-short
description: Write a YouTube Short from one idea - first-second hook spoken and on screen, a timed script under a minute, and a loop ending. Use when the user wants a Short, a short-form version of a topic, or a hook that has to land before the swipe.
---

# yt-short

A Short is decided before the second sentence. This skill writes the
first second three ways - spoken, on screen, first frame - then a
script short enough that every line earns its place.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- One idea only. If there are two, this becomes two Shorts.
- The proof or demonstration that can be shown, not just said.
- Whether it points to a long-form video, and which one.
- Target length in seconds.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. State the one idea in a sentence. If it needs 'and also', split it.
2. Write 3 spoken hooks of 5-12 words and 3 on-screen cards of 6 words or fewer. They are different sentences. Score with `python3 tools/hookscore.py hooks.txt`.
3. Describe the first frame: what is already moving, already in hand, or already shown at 0:00.
4. Write the script as beats of one breath each. The payoff lands before the final line, never after it.
5. Write the last line to echo the first, so a rewatch joins seamlessly. No goodbye, no summary over the join.
6. Time it with `python3 tools/beats.py short.txt --target <seconds>`. Cut beats until the target is met without speeding the voice.
7. Score with `python3 tools/content_scorer.py draft.txt --type short`. Fix the weakest component and clear FAILs.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Spoken hook, on-screen card, first frame description.
- Timed script, beat by beat.
- Caption line with search words, and the one ask.

## Example

Idea: the greeting that kills a video opening. Spoken hook: "Stop
opening with your channel intro." On-screen card: "STOP THE INTRO".
First frame: the creator already mid-sentence, intro graphic crossed
out. Beats name the cost, show the replacement opening, and the last
line returns to the first: "So stop opening with your channel
intro." The loop joins.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A greeting in the first second. The swipe is faster than hello.
- Reading the on-screen text out loud word for word. Two hooks, two sentences.
- Cramming a long-form outline into 50 seconds. One idea, fully paid, beats three ideas teased.
- Ending on 'follow for part two' instead of a payoff. Part two is a thread, not a ransom.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/hookscore.py
tools/beats.py
tools/content_scorer.py
intelligence/hooks/hook-patterns.json
intelligence/retention/retention-patterns.json
shared/knowledge/hooks.json
```
