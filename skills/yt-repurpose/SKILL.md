---
name: yt-repurpose
description: Turn one piece of content into the other YouTube formats - long-form into Shorts and community posts, a LIVE into chapters and clips, a series into a playlist path - without repeating itself. Use when the user says repurpose, cut this into, or wants more from a video they already made.
---

# yt-repurpose

Repurposing is not slicing. Each format has a different viewer with
a different intent, so each version gets its own hook, its own
payoff, and its own ask - or it does not get made.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/brand-memory/examples/best-content.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The source: script, transcript, or the user's summary of the video.
- Which formats are wanted, and the job of each.
- Moments the user already knows landed: comments, retention notes, their own judgment.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Read the source for standalone moments: one idea, one proof, one payoff each. Mark candidates with their timestamps or section names.
2. For each candidate, name the format it suits and why. A moment that needs five minutes of context is not a Short; it is a chapter.
3. Write each version fresh: new hook for the format, payoff inside the version, one ask matched to its job. Route Shorts through `yt-short` rules and community posts through `yt-community` rules.
4. Point each version at the source honestly: 'the full breakdown is linked' only when the source actually contains more.
5. Score each version with `python3 tools/content_scorer.py draft.txt --type <format>`. A version that scores weak is cut, not shipped to fill a quota.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- A map: source moment, format, hook, payoff, ask.
- Each version written out, ready to film or post.
- Moments rejected, with the reason.

## Example

A 12 minute invoicing video yields: a Short on the greeting-cost
moment with its own loop ending, a community poll asking viewers
their most hated admin task before the follow-up video, and a pinned
comment question under the source. The pricing chapter does not
become a Short; it needs the clause chapter before it, so it stays
long-form and is named as the bridge instead.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Posting the same opening line in every format. Each surface is decided separately.
- Clips that tease without paying. A repurposed piece is a whole piece, shorter.
- Repurposing everything. Three strong versions beat nine weak ones, and the weak ones teach viewers to skip you.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/content_scorer.py
tools/beats.py
intelligence/retention/retention-patterns.json
```
