# Output receipt

Every skill returns the same shape. The scores are the point; a draft
without them is a guess with good formatting.

## The format

```
DRAFT
  the content, ready to use or to film
  title, thumbnail text and opening line listed separately

SCORES
  overall score, and the seven dimensions
  the weakest component, named
  a concrete fix for it
  the revised version of that component
  any FAIL overrides, listed separately

NEXT
  the single next action
```

## The rules for filling it

- Weakest component first when something is weak. Do not lead with
  the total and let the problem hide inside it.
- A fix is concrete: the rewritten title or line, not advice about it.
- Numbers in the draft are the user's, or flagged `{{your number}}`.

## When a FAIL override fires

The draft does not ship. State the override, the sentence that
tripped it, and the rewrite that clears it. A FAIL is not a low score
to average away; it is a stop.

## When a score was REVIEWED, not COMPUTED

Some components are judged by reading, not by a tool. Mark those
REVIEWED and say what was checked. Never present a judgment as a
measurement.
