# Prohibited claims

What may never be claimed under this name. The validation stage checks
every draft against this file, and `tools/content_scorer.py` fails a
draft that trips it.

Fill every `{{placeholder}}`.

## Machine-readable

**Prohibited phrases:** `{{guaranteed results, get rich quick, number one in the world}}`

Keep that line exact in shape: comma-separated phrases inside
backticks. The scorer reads it literally.

## Format

One claim per line, in the words a title or script might actually use.
Vague entries ("anything misleading") cannot be checked; specific ones
can.

## Always prohibited

- Guaranteed outcomes of any kind.
- Income, health or weight results presented as typical without proof.
- Numbers, clients or credentials that are not yours.
- A title or thumbnail promise the video does not deliver.
- `{{your always-prohibited claim}}`

## Brand-specific prohibited claims

- `{{a claim competitors make that you refuse to make}}`
- `{{another one}}`

## Numbers I may not state

`{{figures you do not know, may not disclose, or cannot verify}}`

When a script needs one of these, it ships with `{{your number}}` in
the draft and a flag - never with a plausible invention.

## Credentials I do not hold

`{{titles, certifications or affiliations you must not imply}}`

## Health, finance and legal claims

`{{your rule for regulated topics, or "we do not post about these"}}`

If the channel touches regulated topics, the rule here should be
stricter than the platform's, not looser. A disclaimer in the
description does not rescue a claim made in the title.

## How this is enforced

1. `yt-core` reads this file before anything ships.
2. `tools/content_scorer.py` exits non-zero on a prohibited phrase.
3. A FAIL is not negotiated with. The sentence is cut or rewritten
   until the claim is one `positioning.md` allows.
