---
name: yt-comment
description: Write comments and replies that read like a person - pinned comments that open discussion, replies routed by intent, and comment questions turned into videos. Use when the user wants a pinned comment, help replying, or a comment section that works for the channel.
---

# yt-comment

Comments are part of the content surface. This skill writes the
pinned comment that starts the right argument, replies that sound
like the creator, and turns repeated questions into the next video.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/voice.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The video and its one idea.
- Comments to reply to, pasted by the user.
- What the comment section should do: discuss, correct, suggest, buy.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Pinned comment first: one question with a point of view behind it, or the correction/update the video needs. Never 'thanks for watching'.
2. Route replies by intent: genuine question gets an answer, disagreement gets curiosity, praise gets specifics, abuse gets a short boundary or silence.
3. Write in voice.md rhythm. A reply that sounds like a support desk teaches viewers a robot runs the channel.
4. Collect repeated questions into a list. Three viewers asking the same thing is a video brief asking to be written.
5. Never promise in a comment what products.md does not support: prices, dates, results.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Pinned comment, ready to post.
- Replies grouped by intent, ready to paste.
- Repeated questions list, as candidate video titles.

## Example

Pinned comment under the invoicing video: "I showed my invoice. What
is the admin task eating your week that you have never timed?" It
asks for a specific story, not agreement, and the answers become the
next three topics. A disagreement reply asks which clause the viewer
uses instead, and means it.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Engagement bait with no interest in the answers. Viewers can tell, and stop answering.
- Arguing to win. The reply is read by every future viewer, not only the commenter.
- Promising a part two in comments that is not planned. The comment section remembers.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/brand-memory/voice.md
tools/humanizer.py
```
