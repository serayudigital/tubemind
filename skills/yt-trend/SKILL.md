---
name: yt-trend
description: Judge whether a trend is worth joining - its type, how fast it decays, crowding and pillar fit from the user's own collected rows. Use when the user asks about a trend, a topic wave, a format everyone is doing, or whether they are too late.
---

# yt-trend

A trend is borrowed attention with a decay date. This skill asks
the only useful question: does it still have room for your version,
in your pillar, before it decays?

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The trend, described concretely: topic, format, search surge, meme, or series wave.
- Rows the user counted: crowding, age in days, momentum, pillar fit.
- Proof or experience the user brings that early versions lacked.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the trend type using `intelligence/trends/trend-signals.json`. Type decides decay speed; a meme and a format are different clocks.
2. Collect rows by hand: how many comparable channels covered it this week, whether channels your size joined, whether comments still ask questions.
3. Rank with `python3 tools/trend_analyzer.py trends.tsv --pillars "<pillars>"` when there is more than one candidate.
4. Apply the fit test: would your audience thank you for joining, and can the trend carry your one true thing without bending it?
5. Decide MAKE, CONSIDER or SKIP with the weakest component named. A skip with a reason is a result, not a failure.
6. If making it, write packaging that is yours: your proof in the title, not the trend's wording copied.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Verdict per trend with component scores.
- Weakest component and what would have to change.
- If making it: working title and the angle only this channel brings.

## Example

A format wave in the niche, visible 6 days, crowded on large
channels but untouched at the user's size, pillar fit natural. The
analyzer ranks it CONSIDER with crowding weakest. The decision:
make it this week with the user's own numbers in the title, or skip
it entirely next week when the second wave arrives.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Joining because it is trending, with no pillar fit. Borrowed attention teaches viewers the wrong channel.
- Claiming a trend will perform. Fit and timing are judgments, labeled as such.
- Scraping trend pages or other channels to fill the table. Rows are counted by hand or the table stays honest about gaps.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/trend_analyzer.py
intelligence/trends/trend-signals.json
```
