---
name: yt-audit
description: Diagnose channel performance and packaging across recent videos - what to fix first, in what order, with evidence from the user's own numbers and drafts. Use when the user asks for an audit, what to fix, or why growth stalled.
---

# yt-audit

An audit is a ranked repair list, not a report card. This skill
reads packaging, openings and the user's own numbers together, then
names the one fix that unlocks the others.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/brand-memory/examples/rejected-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- Recent titles, thumbnail text and opening lines, ideally 10 videos.
- The user's own metrics table for tools/analytics.py, where available.
- Channel page facts for the rubric: banner, about, playlists.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score packaging across the set: run titles through `python3 tools/hookscore.py titles.txt` and look for the repeating weakest property.
2. Read openings against titles: does the first line confirm the promise, or spend the click on intro?
3. Run `python3 tools/analytics.py videos.tsv` when numbers exist. Weakest lever first; small samples described, not concluded.
4. Score the channel page with `shared/knowledge/profile_rubric.json`.
5. Rank fixes by leverage: the repeating packaging flaw before the banner, the opening before the upload schedule.
6. Return the repair list in order, each fix concrete enough to apply to the next upload.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Ranked repair list with evidence per item.
- The one fix to apply first, and how to know it worked on your own rows.
- What is already working and should not be changed.

## Example

Ten titles scored: specificity is weakest in eight, because none
carries a number the creator actually has. Analytics agree: CTR is
the weakest lever on their rows. The first fix is not a new upload
schedule; it is putting their own figure in the next four titles and
comparing those rows to the previous ten.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Auditing from vibes without the titles and numbers in front of you.
- Recommending everything at once. A ranked list with a first fix beats a transformation plan.
- Comparing CTR to a blog benchmark. Traffic mix differs; your rows against your rows is the honest scale.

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
tools/analytics.py
tools/content_scorer.py
shared/knowledge/profile_rubric.json
intelligence/performance/performance-model.json
```
