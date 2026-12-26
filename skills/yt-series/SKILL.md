---
name: yt-series
description: Design a series and its playlist path - the series promise, episode order, numbering, and how each episode pays off alone while pulling the next. Use when the user wants a series, part two, a playlist structure, or viewers binge but do not subscribe.
---

# yt-series

A series is a promise with a number on it. This skill designs the
promise, the order, and the bridges, so each episode stands alone
and still makes the next one feel necessary.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The series topic and who it is for.
- How many episodes the user can honestly finish.
- Existing videos that belong in the playlist already.
- What a viewer can do after the final episode.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the series promise in one sentence: who, what transformation or answer, over how many episodes.
2. Order episodes by viewer need, not by production ease. Episode 1 must work for a stranger with no context.
3. Give each episode its own payoff. The thread to the next episode is a bonus named at the end, never this episode's answer withheld.
4. Title episodes so the series reads in a playlist: shared shape, specific promise per episode, part number where it helps orientation.
5. Design the playlist: title in search words, description naming who should watch in what order, first video chosen as the door.
6. Plan the ending: final episode payoff, then the bridge to the next series, product, or community.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Series promise and episode map with working titles.
- Playlist title, description, and episode order.
- Bridge lines between episodes and the final next step.

## Example

Series: 'Fix Your Invoicing', 4 episodes for freelancers. Episode 1
stands alone on the cost of formatting. Episode 2 the clause.
Episode 3 the template filled in live. Episode 4 pricing, which
bridges to the pricing series. Each title carries its own promise;
the playlist description tells a new viewer to start at episode 1
and what they will have by episode 4.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Withholding each episode's payoff to force the next click. Viewers learn, and stop starting.
- Numbering videos that are not a series. Part 7 of nothing is a warning, not an invitation.
- A playlist titled with the channel's internal name instead of the viewer's search words.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/templates/content-brief.md
tools/content_scorer.py
intelligence/retention/retention-patterns.json
```
