---
name: yt-human
description: Run the AI-fingerprint pass on a script, title or description - rhythm, structure and stock phrases - so it sounds like the creator, not a template. Use when the user says it sounds like AI, wants it humanized, or a draft reads generated.
---

# yt-human

Generated text has a sound: even rhythm, stock phrases, adjectives
where numbers should be. This skill removes the fingerprint without
removing the meaning, and shows every change it made.

## Before you write

Read the brand memory this skill depends on. An unfilled file is full
of `{{placeholders}}` and is treated as unset, never guessed at.

- `shared/brand-memory/voice.md`
- `shared/brand-memory/identity.md`
- `shared/brand-memory/prohibited-claims.md`
- `shared/guidelines/writing-rules.md`
- `shared/guidelines/platform-facts.md`

If identity, voice or audience is still placeholder, stop and ask the
one batched round from `yt-core` instead of writing around the gap.

## Inputs

- The draft text.
- Voice profile from voice.md, especially never-say words and pace.
- Whether the user wants the cleaned text, the report, or both.

If a required input is missing, ask for it in one batched question.
Do not invent a number, a client, a result or a credential to fill
the hole; ship `{{your number}}` and flag it instead.

## Workflow

1. Measure first: `python3 tools/detector.py draft.txt` for the five checks and the weakest one.
2. Clean with `python3 tools/humanizer.py draft.txt --report`. Read the report; a replacement that breaks meaning is reverted by hand.
3. Fix rhythm by reading aloud: vary sentence length, cut sentences that only restate, move the number to the front where voice.md says it lives.
4. Replace abstractions with the concrete thing from the user's material. If the concrete thing is unknown, flag it instead of inventing it.
5. Re-run detector on the result and show before/after. The score is a fingerprint check, not proof of authorship; say so.

## Output

Return the TubeMind shape from `shared/templates/output-receipt.md`:
DRAFT, SCORES with the weakest component named and fixed, NEXT with
the single next action. For this skill the draft contains:

- Cleaned draft.
- Change report: what was removed or replaced, and why.
- Detector before/after with the weakest check named.

## Example

Draft: "In today's fast-paced world, leveraging a robust invoicing
system is crucial." Cleaned in the creator's voice: "I billed four
hours a week for formatting. Here is the template that stopped it."
The slop is gone, the number is the creator's own, and the sentence
sounds like a person who was there.

The example shows shape, not numbers to copy. Any figure in a real
draft is the user's own or it is flagged.

## Traps

- Humanizing by adding typos or slang the creator never uses. The goal is their voice, not a costume.
- Letting the tool delete a phrase that carried meaning. The report exists so a human checks.
- Claiming the detector proves who wrote it. It measures surface fingerprints, nothing more.

## What this skill does not do

- It does not upload, schedule or automate anything. It produces
  drafts and scores; the user films and uploads.
- It does not scrape YouTube or read a private account. Research
  works from what the user collects by hand.
- It does not predict clicks, retention or revenue, and it does not
  promise a result. Scores estimate quality against written criteria.

## Files

```
tools/humanizer.py
tools/detector.py
shared/knowledge/slop.json
```
