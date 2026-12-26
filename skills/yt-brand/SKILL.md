---
name: yt-brand
description: Define and guard the channel's brand identity and voice consistency - positioning, pillars, visual system and the words the channel never says. Use when the user wants to build or fix their brand, keep voice consistent, or the channel sounds like a different person each upload.
---

# yt-brand

Brand here is not a logo. It is the set of decisions that make ten
videos feel like one channel: position, pillars, voice, look, and
the claims that are never made.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- What the channel is trying to be known for, in the user's words.
- Recent titles and scripts that feel on-brand and off-brand.
- Offers and proof the brand may honestly claim.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Audit the last ten titles and openings against positioning.md. Mark drift: topics that performed but pulled the channel off position.
2. Write or repair the position sentence, the three allowed claims, and the wedge. Vague here means vague everywhere downstream.
3. Tighten voice.md: never-say list short and specific, rhythm described, title and thumbnail habits stated.
4. Tighten visual-guidelines.md until a stranger could recognize the grid: composition, text, colors, face.
5. Record the decisions in brand memory files, not in chat. The files are what every other skill reads.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Position sentence and three allowed claims.
- Updated voice and visual rules, written into brand memory.
- Drift list: what to stop making, and why.

## Example

The channel drifted into tool reviews because they were easy to
film, while the position is documents and numbers for freelancers.
The brand fix is not a new logo: it is retiring the review pillar,
keeping the invoice series as the signature, and writing the
never-say list the scripts kept tripping on.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Brand work that ends in a mood board instead of decisions written into the files skills read.
- A position so broad it excludes nobody. If every video fits, the position decides nothing.
- Copying a bigger channel's identity. Recognition borrowed is recognition owed.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/positioning.md
shared/brand-memory/voice.md
tools/detector.py
```
