---
name: yt-viral
description: Research what is working in the niche from videos the user collected by hand - ranked by outlier multiple against their own set, title formulas named, patterns extracted. Use when the user asks what is working, wants topic research, or brings a list of videos that performed.
---

# yt-viral

Research here is manual and honest: videos the user collected,
compared to each other. This skill finds the patterns worth stealing
- structures, never scripts - and says when the set is too mixed to
read.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- A TSV of collected videos: title, channel, views, and likes/comments where known. Collected by the user watching, never scraped.
- The niche boundary: which channels count as comparable.
- What the user wants from the research: topics, packaging, or formats.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check the set before reading it: one niche, comparable channels, enough rows. A mixed set produces mixed conclusions; say so.
2. Rank with `python3 tools/swipe.py captured.tsv --out shared/state/swipe.md`. Outlier multiple is views against the median of the set.
3. Read the top rows for structure: title formula, promise shape, format, length where known. Name the formula using `shared/knowledge/hooks.json`.
4. Read the bottom rows too. What the niche's flops share is also information.
5. Translate patterns into the user's pillars: 3 topic or packaging ideas that use the structure with their own proof, not the original's.
6. Record patterns, not scripts, in `competitors.md` swipe notes.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked swipe file with formulas named.
- Patterns that repeat in the top rows, and in the bottom rows.
- 3 ideas for this channel using the structures, with working titles.

## Example

Twelve collected videos from four comparable channels. The top three
by outlier multiple all name a cost in the title; the bottom four
are topic labels. The translation is not their topics - it is three
cost-titled ideas from the user's own pillars, each with proof only
this channel can show.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Comparing a giant channel's views to a small channel's and calling it a pattern. Outlier multiple within a comparable set, or nothing.
- Copying a script or title word for word. Structure is research; wording is theft.
- Treating one outlier as a strategy. Check what it shares with the next best before building on it.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/swipe.py
shared/knowledge/hooks.json
intelligence/performance/performance-model.json
```
