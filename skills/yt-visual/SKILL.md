---
name: yt-visual
description: Art-direct the thumbnail and the video's look - composition, focal point, thumbnail text placement, shot list and on-screen text spec - against the channel's visual guidelines. Use when the user asks what a thumbnail should look like, wants a shot list, or their grid looks like twelve channels.
---

# yt-visual

A thumbnail is read at postage-stamp size next to ten others. This
skill designs for that size: one focal point, three words or fewer,
and a grid that looks like one channel.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The title and promise the thumbnail must pair with.
- What can be shown: face, object, result, screenshot, place.
- The channel's visual guidelines, or the admission there are none yet.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read `visual-guidelines.md`. If it is placeholder, propose the look in one line and get it written there before designing one-offs.
2. Name the focal point: the one thing the eye lands on. Everything else is support or clutter.
3. Write thumbnail text of 3 words or fewer that adds to the title. Place it where the interface and the duration badge will not cover it.
4. Specify composition in words a designer or the user can execute: subject position, background, colors, expression that is honest for the content.
5. Run the small-size test in description: shrink it mentally to a phone feed and say what survives. If the words die, cut words before enlarging them.
6. Give the shot list for the video itself: opening frame, proof shots, B-roll, on-screen text moments, end screen frame.
7. Check the grid: how this thumbnail sits beside the last eleven. Recognition is a feature; sameness is a bug.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Thumbnail spec: focal point, text, composition, colors.
- Shot list with opening frame and proof shots.
- On-screen text spec: when, how many words, where.

## Example

Title: "I Billed 4 Hours a Week for Formatting". Thumbnail: the
creator holding an invoice, one line highlighted, text "4 HOURS A
WEEK" in the accent color from the guidelines, face on the left,
invoice on the right, nothing else. At small size the figure and the
paper survive; the expression is annoyed, not shocked, because the
video is a confession, not a stunt.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Five elements competing. At small size, five elements is zero elements.
- Thumbnail text repeating the title, or a sentence shrunk to fit.
- A shocked face the video does not earn. The grid remembers, and so do viewers.
- Designing one thumbnail against no guidelines, then wondering why the grid looks random.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/visual-guidelines.md
shared/knowledge/profile_rubric.json
intelligence/hooks/hook-patterns.json
```
