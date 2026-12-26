---
name: yt-live
description: Plan a YouTube LIVE - rundown, opening loop for late joiners, segments, Q and A handling, and how the replay becomes chapters and clips. Use when the user wants to go live, needs a stream plan, or their lives drift and die.
---

# yt-live

LIVE viewers join mid-stream and leave without ceremony. This skill
plans a rundown with a loop opening, segments that pay off on their
own, and a replay that is worth chapters afterwards.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The LIVE's job: teach, fix, sell, celebrate, or answer.
- Length the user can actually hold, and who moderates.
- Material to work on live: viewer titles, questions, demonstrations.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Write the opening loop: what this is, who it is for, what happens next, in two sentences the host repeats as people arrive.
2. Build segments of 10-20 minutes, each with its own payoff, so a viewer joining at any point gets a complete piece soon.
3. Plan the interaction rhythm: when questions are taken, how they are chosen, what gets pinned, what the moderator removes.
4. If selling, name the offer once per segment from products.md exactly, with disclosure. A LIVE is not a loophole in the claims rules.
5. Plan the replay before going live: chapter titles, the clip moments to mark, the pinned comment for the replay.
6. Write the closing: summary of what was decided, the next LIVE or video named, one ask.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rundown with segments and timings.
- Opening loop script and segment transitions.
- Replay plan: chapters, clips, pinned comment.

## Example

Title-fixing LIVE, 60 minutes. Opening loop every segment: "I fix
viewer titles live; drop yours in chat; we are on the third fix."
Four segments of three titles each, questions between segments, the
template mentioned once with its price from products.md, replay
chaptered by fix so searchers find their exact problem.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Starting with waiting-room silence and 'we will start soon'. The replay keeps it forever.
- Reading chat at random for an hour. Segments give joiners a reason to stay.
- Claims made live that would fail validation in a script. The rules do not pause for LIVE.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/beats.py
tools/content_scorer.py
intelligence/hooks/hook-patterns.json
```
