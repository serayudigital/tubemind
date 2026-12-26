---
name: yt-description
description: Write the YouTube description - first lines with search words, chapter timestamps, links, credits and disclosure - and lint it before publishing. Use when the user asks for a description, chapters, timestamps, or what to put under the video.
---

# yt-description

The description is the part of the video a searcher reads and a
viewer scans. This skill writes it as a table of contents with a
promise on top, not as a keyword dump with links.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/identity.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/products.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The title and the promise it makes.
- Chapter list with rough timestamps from the edit or script.
- Links that belong: product, playlist, sources, credits.
- Disclosure needed: sponsor, affiliate, gifted product, or none.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. First lines restate the promise with the search words as plain language. This is the part shown before 'more'.
2. Chapters start at 0:00, increase, and are titled in the viewer's words for each sub-question. Three or more, or none.
3. Links get one line each saying what the viewer gets there. One primary path; the rest are reference.
4. Credits and disclosure sit where a viewer will actually see them, in plain words, not buried under hashtags.
5. Hashtags last, a few specific labels: topic, audience, series name.
6. Lint with `python3 tools/caption_linter.py description.txt --keywords "<search phrases>"` and fix every FAIL, then the weakest WARN.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Full description, ready to paste.
- Chapter list with timestamps.
- Lint result with the weakest check named and fixed.

## Example

First line: "The invoice template that ended four hours a week of
formatting, and the clause that made it necessary." Then chapters:
0:00 The invoice that started it, 1:12 The clause nobody reads,
3:40 The template, filled in live, 6:05 What I charge now. Then the
template link with one line about what it contains, then three
hashtags naming topic and series.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- A wall of hashtags where sentences should be. Labels describe; stuffing describes nothing.
- Chapter timestamps that do not start at 0:00 or do not increase. The linter fails them, and viewers cannot use them.
- Disclosure hidden at the bottom. If a link earns money, the description says so where it is read.
- Copying the title as the first line. The description adds the search words and the proof, not a repeat.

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
shared/guidelines/platform-facts.md
```
