---
name: yt-competitor
description: Map the channels your audience actually treats as alternatives - how they package, what they prove, and the questions they answer badly. Use when the user asks about competitors, benchmarking, or where their channel fits.
---

# yt-competitor

Your competitor is not the biggest channel in the niche. It is the
channel your viewer watches instead of you. This skill maps those,
and finds the gap you can honestly own.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/audience.md`
- `shared/brand-memory/competitors.md`
- `shared/brand-memory/positioning.md`
- `shared/brand-memory/content-pillars.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The shortlist from competitors.md, or the channels viewers mention in comments.
- Collected videos per channel for tools/swipe.py, gathered by watching.
- Questions viewers ask that nobody answers well.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Build the shortlist from the audience's behavior: channels named in comments, channels the user watches for the same job. Three to five, comparable in size where possible.
2. For each, record packaging habits: title shapes, thumbnail style, opening lines, lengths, series. Patterns, not scripts.
3. Run collected rows through `python3 tools/swipe.py captured.tsv` per channel or as one comparable set.
4. Find the answer gap: viewer questions the shortlist dodges, answers vaguely, or answers without proof. This is the valuable output.
5. Map the position: where this channel sits among them, and the wedge it can own first.
6. Write the update into `competitors.md`, including what we do not copy.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Shortlist map: known for, packaging habits, proof shown and never shown.
- The answer gap, as specific viewer questions.
- The wedge: narrow topic or format to own first, with 3 working titles.

## Example

Three comparable channels all teach invoicing tools; none shows a
real invoice or names a price. The gap is proof. The wedge: the
channel that shows the document and the number every time, starting
with the cost confession video the others cannot make because they
never show their own paperwork.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Benchmarking against a channel 100x your size and copying its topics. Their audience is not your audience yet.
- Copying titles or thumbnails. Habits and structures are research; assets are theirs.
- A competitor list with no gap. If everyone answers everything, the shortlist is wrong or the niche reading is lazy.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/swipe.py
shared/brand-memory/competitors.md
intelligence/performance/performance-model.json
```
