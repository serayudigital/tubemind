---
name: yt-plan
description: Build the upload plan - what to publish, in which format, in what order, and why each slot exists - from the pillars, the idea bank and the user's real production capacity. Use when the user asks what to upload, wants a content calendar, or has ideas but no sequence.
---

# yt-plan

A plan is a sequence of promises, not a list of topics. This skill
turns pillars and capacity into slots, each with a working title and
a reason, so filming day never starts with 'what do I make'.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- Production capacity honestly stated: videos per week the user finishes.
- Pillars and signature series from brand memory.
- Idea bank, including working titles where they exist.
- Any fixed dates: launches, seasons, collaborations.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check capacity first. A plan that needs 3 videos a week from a 1 video creator is fiction with dates on it.
2. Sort ideas by pillar and by job: search, depth, proof, community, sales. A month of only one job starves the others.
3. Sequence for the viewer, not the calendar: a search video that finds strangers, then a depth video that keeps them, then proof, then the ask.
4. Give every slot a working title and thumbnail text. An idea without packaging is a topic, and topics slip.
5. Leave slack: one slot in the plan is deliberately empty for the timely idea or the week life happens.
6. Name what is not in the plan and why, so drift is a decision, not an accident.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Slot list: date or order, format, working title, pillar, job, reason.
- Pillar mix against the target in content-pillars.md.
- Ideas parked, with the reason each waits.

## Example

Capacity: 1 long-form a week plus 2 Shorts cut from it. Week 1: the
search video answering the question comments keep asking. Week 2:
the depth video that proves the method on a real example. Week 3:
the series episode returning viewers are waiting for. Week 4: slack,
held for the timely topic or rest. Each slot carries its working
title, so filming starts from packaging, not from a blank page.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Planning to an upload rhythm the user has never kept. The plan fails, then the channel feels like failure.
- A calendar of topics with no titles. Packaging debt comes due on filming day.
- Every slot chasing search, none serving subscribers. Strangers arrive to a channel that never talks to them again.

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
tools/trend_analyzer.py
intelligence/trends/trend-signals.json
```
