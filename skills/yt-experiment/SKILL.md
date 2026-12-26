---
name: yt-experiment
description: Design honest A/B tests for titles, thumbnails, formats and asks - one variable, a decision rule written before results, and sample limits stated plainly. Use when the user asks which title is better, wants to test thumbnails, or keeps changing everything at once.
---

# yt-experiment

An experiment with no decision rule is just two uploads and an
opinion. This skill writes the variable, the rule and the sample
limit before anything is published.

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

- The question: title shape, thumbnail style, format, length, ask.
- What the user can actually vary without breaking the series promise.
- Their own baseline rows for the metric being read.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. One variable. Title or thumbnail or format, never all three, or the result teaches nothing.
2. Write the decision rule before publishing: which metric from the user's own analytics, compared how, over how many videos.
3. State the sample limit honestly: small channels need more videos per variant, and some questions cannot be answered at current size. Say which.
4. Keep everything else constant: pillar, length band, upload rhythm, ask.
5. Read results with `python3 tools/analytics.py videos.tsv`, variants compared to each other, and record the outcome in the hook bank or best-content examples.
6. A null result is a result: it frees the user from a superstition. Report it as plainly as a win.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Experiment design: variable, variants, decision rule, sample plan.
- What would make the test invalid, stated before it runs.
- After results: verdict and the rule now written into brand memory.

## Example

Question: do cost titles beat question titles on this channel?
Variable: title shape only, same pillar and length band, 4 videos
each, decision rule written first: median CTR on the user's rows,
winner needs the higher median and no retention collapse. If the
medians tie, the rule says keep the shape the creator writes faster.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Changing title, thumbnail and topic, then crediting the title.
- Deciding the winner by the single best video. Medians over rows, or it is a story.
- Promising statistical certainty a small channel cannot have. Honest limits are part of the design.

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
tools/hookscore.py
shared/templates/hook-bank.md
intelligence/performance/performance-model.json
```
