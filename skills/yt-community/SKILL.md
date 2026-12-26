---
name: yt-community
description: Write community posts and polls that research the next video while keeping subscribers warm between uploads. Use when the user wants a community post, a poll, or a way to ask the audience something useful.
---

# yt-community

A community post is research disguised as conversation. This skill
writes posts whose answers change what gets filmed next, instead of
filler that asks viewers to do the channel's homework.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- What decision the answers will inform: topic, title, format, series direction.
- The next upload the post should warm up, if any.
- Images available: frame from filming, chart, before-and-after.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Name the decision first. A post whose answers change nothing is filler; cut it or give it a job.
2. Poll options must be real alternatives the user would happily make. A poll with one real option and three jokes teaches nothing.
3. Question posts ask for a specific story or number from the viewer's life, not agreement with the creator.
4. Tease with proof, not promises: a frame, a result, a document - never a claim the video has not earned yet.
5. Close the loop: when the video ships, the post's question is answered in it, and the pinned comment says so.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Post text ready to publish, with poll options if used.
- The decision the answers inform, stated plainly.
- Follow-up line for when the video ships.

## Example

Before filming the pricing video, a poll: "What do you charge for
the formatting hour: nothing, hourly, or baked into the fee?" The
answers split three ways, the video opens with that split, and the
community post did research no keyword tool could.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Polls whose result is ignored. The audience learns their vote is decoration.
- Announcing uploads that slip. A community tab full of broken dates is a credibility leak.
- Asking 'what should I make next' with no options. Open questions get silence; choices get votes.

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
shared/templates/output-receipt.md
```
