---
name: yt-conversion
description: Design the path from video to offer - product, membership, affiliate or sponsor - as honest planning with disclosure and no promised results. Use when the user wants to sell better, add memberships, take sponsors, or a video gets views but no action.
---

# yt-conversion

Conversion is a path, not a pitch. This skill designs one clear
next step per video, priced and disclosed honestly, from what
products.md actually supports.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/products.md`
- `shared/brand-memory/audience.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The offer exactly as written in products.md: price, deliverable, where bought.
- The video's job and where the viewer is in the funnel.
- Disclosure required: sponsor, affiliate, gifted, or none.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Check the offer exists in products.md with exact facts. If price or deliverable is placeholder, the script does not state it.
2. Match ask to intent: a search viewer with a problem can hear an offer; a cold Shorts viewer gets the next video first.
3. Place the ask after value is delivered, once, with the path named plainly: description link, playlist, membership tab.
4. Write disclosure into the script and description in plain words, where it is heard and read, not buried.
5. Score with `python3 tools/content_scorer.py draft.txt --type long` and read the conversion dimension's weakest component.
6. Plan measurement from the user's own numbers only: clicks or sales they can see, compared across their videos. No promised conversion rate.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- The one ask, its placement in the script, and the path.
- Disclosure lines for script and description.
- What to measure afterwards, from the user's own data.

## Example

The invoicing video delivers the template free in the description,
and the ask is the paid pack with the clause library, priced exactly
as products.md states, mentioned once after the payoff. The
affiliate link to the invoicing tool is disclosed in the same breath
it is recommended, not in a footnote.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Inventing scarcity, deadlines or bonuses the offer does not have.
- Asking before delivering. The pitch lands after the payoff or it lands as an ad break.
- Promising income or results the product cannot guarantee. That is a prohibited claim, and validation fails it.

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
shared/brand-memory/products.md
shared/brand-memory/prohibited-claims.md
```
