---
name: yt-analytics
description: Read the user's own YouTube metrics - CTR, retention, watch time, engagement levers, format medians, packaging score correlation - and turn them into one recommendation for the next video. Use when the user pastes analytics, asks which format works, or whether their packaging scores mean anything.
---

# yt-analytics

Your numbers, compared to each other, are the only benchmark that
exists for your channel. This skill reads them back as a decision:
the weakest lever, and the next video that tests fixing it.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- A TSV copied from the user's own analytics: title, format, views, and CTR, average view duration, likes, comments, shares, subscribers where shown.
- Packaging scores recorded at publish time, if the user kept them.
- The question the user wants answered.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check the table before reading it: enough rows, consistent columns, numbers copied as shown. Gaps are stated, not filled.
2. Run `python3 tools/analytics.py videos.tsv`. Read weakest lever, format medians, and packaging correlation in that order.
3. Apply sample rules: under 5 rows describe only; a format needs 3 rows to win; correlation is a hint about your packaging, not a law.
4. Explain each metric in plain words using `intelligence/performance/performance-model.json`. Interpretation is labeled as interpretation.
5. End with one next video designed to test the weakest lever, with its working title.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Lever table with medians and row counts.
- Weakest lever named, with the concrete fix.
- The next video that tests it, working title included.

## Example

Fourteen rows: CTR is the weakest lever against its own best rows,
retention is healthy once clicked. The recommendation is packaging,
not topic: the next video keeps the proven topic shape and puts the
creator's own figure in the title, then those rows are compared to
the previous fourteen. No benchmark from the internet is consulted,
because none exists for this channel.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Inventing a benchmark CTR or retention figure. There is no published one for the niche.
- Concluding from 3 rows. Describe, collect, then decide.
- Treating correlation between packaging score and CTR as proof. It is a hint to test, on your rows.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/analytics.py
intelligence/performance/performance-model.json
```
