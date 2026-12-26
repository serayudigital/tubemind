---
name: yt-video
description: Write a long-form YouTube video from a raw idea - packaging first, then the opening lines, chapter structure, full script and payoff - in the user's own voice and scored before they film it. Use whenever the user wants a video script, says 'make a video about X', 'what should I say', or has a topic but no structure yet.
---

# yt-video

A long-form video is a promise kept over time. This skill writes the
promise first, then the script that keeps it chapter by chapter, so
the viewer who clicked the title is still there at the payoff.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The topic, and the one true thing the video proves or teaches.
- The goal: search, depth, proof, community or sales. One goal.
- Target length the user can actually film and edit.
- Proof available on screen: demonstration, numbers, receipts.
- Series and episode, if it belongs to one.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Fill `shared/templates/content-brief.md`. If the goal or the one true thing is empty, ask before writing a word of script.
2. Write packaging before script: 3 title options, thumbnail text of 3 words or fewer, and the promise in one sentence. Score titles with `python3 tools/hookscore.py titles.txt`.
3. Pick the winning packaging with the user or by score plus judgment, then write 3 opening lines that confirm that exact promise. No greeting, no channel intro.
4. Outline chapters that escalate: each chapter raises stakes or specificity, chapter titles in the viewer's words, the payoff chapter named before writing begins.
5. Write the script section by section. One idea per section, concrete turn in every section, open loops named where they open and where they close.
6. Write the ending as a bridge: payoff delivered, then one specific next video named with a reason. One primary ask only.
7. Time it with `python3 tools/beats.py script.txt --target <seconds>` and fix long beats and the weakest stretch.
8. Score the whole draft with `python3 tools/content_scorer.py draft.txt --type long --keywords "<search phrases>"`. Fix the weakest component, re-run, and clear every FAIL before returning.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Working title plus 2 alternates, thumbnail text, opening line.
- Chapter outline with rough timestamps.
- Full script, section by section, with on-screen notes where proof is shown.
- The one ask, and the bridge to the next video.

## Example

Topic: a freelancer who loses hours to invoice formatting. Packaging:
title "I Billed 4 Hours a Week for Formatting", thumbnail text
"4 HOURS A WEEK", opening line "This invoice is why I changed my
prices, and the formatting line is the smallest problem on it."
Chapters escalate from the invoice, to the clause that caused it, to
the template that fixed it, and the payoff shows the template filled
in live. The bridge names the pricing video as the next step.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Writing the script first and inventing a title after. The title then promises something the script only half delivers.
- A four minute setup chapter named Intro. Context comes after the viewer knows they clicked the right video.
- Saving the answer for part two. The payoff is owed in this video; the series thread is a bonus, not a hostage.
- Two asks at the end. Subscribe, comment, buy and watch next is the same as none.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py
tools/hookscore.py
tools/beats.py
intelligence/hooks/hook-patterns.json
intelligence/retention/retention-patterns.json
shared/knowledge/hooks.json
shared/templates/content-brief.md
```
