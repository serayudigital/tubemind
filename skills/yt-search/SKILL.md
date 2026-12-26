---
name: yt-search
description: Optimize for YouTube search - the words viewers type, placed in title, description, chapters and spoken script as plain language. Use when the user asks about SEO, keywords, getting found, or a video nobody can discover.
---

# yt-search

Search on YouTube is a viewer typing their problem. This skill puts
their words where they are read - title, first description lines,
chapters, and the spoken script - without stuffing anything.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The video's one idea and the question it answers.
- Audience keywords from audience.md, in the viewer's words.
- Current title and description, if optimizing an existing video.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Choose one primary phrase: the words the viewer types, matching the one idea of the video. Industry words lose to viewer words.
2. Place it early in the title as plain language, inside the promise, not bolted on after a dash.
3. First description lines restate the promise with the phrase; chapter titles carry the sub-questions in viewer words.
4. Say the phrase out loud in the opening so captions and transcript carry it too.
5. Hashtags stay labels: topic, audience, series. Lint with `python3 tools/caption_linter.py description.txt --keywords "<phrase>"`.
6. Check honesty: the video answers the phrase it targets. Ranking for a question you dodge is bait with metadata.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Primary phrase and where it sits: title, description, chapters, script.
- Rewritten title and first description lines.
- Lint result with weakest check fixed.

## Example

Viewers type 'freelance invoice template', not 'invoicing workflow
optimization'. The title keeps its cost hook and carries the phrase:
'I Billed 4 Hours a Week for Formatting (My Invoice Template)'.
Chapters name the sub-questions, and the opening line says the
phrase out loud once, naturally.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Keyword stuffing the description. It reads as spam to viewers and caps the search score here.
- Targeting a phrase the video does not answer. Searchers bounce, and the video teaches the wrong lesson.
- Chasing volume phrases from tools instead of the words in your own comments.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/caption_linter.py
intelligence/seo/seo-rules.json
shared/brand-memory/audience.md
```
