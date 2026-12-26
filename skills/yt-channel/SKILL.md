---
name: yt-channel
description: Audit the channel page against a weighted rubric - banner, about, trailer, thumbnail grid, playlists - and rewrite the weak parts. Use when the user asks about their channel page, bio, banner, or why visitors do not subscribe.
---

# yt-channel

A stranger arriving from one video decides from the channel page
whether this is a channel or a pile of uploads. This skill scores
that page honestly and fixes the weakest item first.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/visual-guidelines.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- Current banner text, about text, handle and channel name.
- Recent titles and thumbnail descriptions, or the user's account of them.
- Playlists and featured video, if any.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Score each item in `shared/knowledge/profile_rubric.json` honestly against its full-marks description. Generous scores help nobody.
2. Name the weakest item and fix that one first. A new banner does not rescue a grid of topic-label titles.
3. Rewrite banner and about text from positioning.md: who, what, when, one proof. Sentences, not keyword soup.
4. Choose the featured video or trailer job: answer 'what is this channel' for a stranger, or admit none exists yet and plan it.
5. Re-score after fixes and show before/after per item.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Rubric scores per item with evidence.
- Weakest item named, with the rewrite or fix applied.
- New banner and about text, ready to paste.

## Example

The grid scores lowest: twelve thumbnails, twelve styles, titles
that are topic labels. The fix is not a new banner; it is the
thumbnail system from visual-guidelines.md applied to the next four
uploads, plus retitling the two pinned videos as promises. Banner
text is rewritten after, from the same positioning sentence.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Redesigning decoration while titles stay vague. The rubric weights exist to prevent exactly this.
- About text written for search engines instead of the stranger deciding to subscribe.
- Scoring from memory of the channel instead of what is actually on the page.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
shared/knowledge/profile_rubric.json
tools/content_scorer.py
```
