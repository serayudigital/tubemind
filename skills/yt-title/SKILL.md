---
name: yt-title
description: Write and score YouTube title and thumbnail text as one packaging promise, with alternates ranked and the weakest component fixed. Use when the user asks for a title, thumbnail words, 'will this get clicked', or has a finished video with weak packaging.
---

# yt-title

Title and thumbnail are one promise in two parts: the thumbnail
shows, the title says, and neither repeats the other. This skill
writes the pair together and scores the pair, not the title alone.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- What the video actually delivers, in one sentence. Packaging cannot outrun this.
- The audience and the words they would type into search.
- Thumbnail image available: face, object, result, screenshot.
- Any number that is the user's own and may be stated.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the promise sentence first: who this is for, what changes, what it costs. If the video does not deliver it, the promise is rewritten, not the truth.
2. Generate at least 5 title options across different formulas in `shared/knowledge/hooks.json` - cost, contradiction, number, question, negative command. Five versions of one formula is one option wearing hats.
3. For each serious title, write thumbnail text of 3 words or fewer that adds information instead of repeating the title.
4. Score titles with `python3 tools/hookscore.py titles.txt`. Read the weakest property of the leader, not only the total.
5. Check the pair at small size in words: could a stranger say what the video is about and why it matters, in one glance?
6. Check honesty against the draft or outline: every word of the promise delivered inside the video, early enough to feel paid.
7. Return the winning pair, the runner-up, and the reason the others lost, so the user learns their own packaging taste.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Winning title + thumbnail text pair, with scores.
- Runner-up pair and when to prefer it.
- Rejected options with the reason each lost.

## Example

Video delivers a template that ends invoice formatting. Weak pair:
title "My Invoicing Process Explained", thumbnail "MY PROCESS" - a
topic label, repeated. Stronger pair: title "I Billed 4 Hours a Week
for Formatting", thumbnail "4 HOURS A WEEK" - a cost, a number, and
the thumbnail adds the figure the title already earned. The runner-up
leads with the fix instead of the cost, for a search audience.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Clickbait the video does not pay. It may earn one click and spend the channel's credibility.
- Thumbnail text copying the title. Two parts of one promise, not the same sentence twice.
- Clever wordplay a stranger cannot parse at small size. Specific beats clever.
- Inventing a number for the title. The figure is the user's own or the title goes without.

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
tools/content_scorer.py
intelligence/hooks/hook-patterns.json
shared/knowledge/hooks.json
shared/templates/hook-bank.md
```
