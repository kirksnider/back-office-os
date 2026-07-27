# The handoff card

The single contract every specialist reads and writes. There is one format, defined here, and no
specialist invents its own. If you only read one file in this repo, read this one.

> **The rule behind the rule:** a handoff protocol written in prose is a suggestion. This one is
> checked. `validate_handoff.py` parses every card and exits non-zero on a malformed one, so a bad
> handoff fails loudly at the moment it is created instead of quietly two specialists later.

---

## Why cards instead of a conversation

Work moves between specialists as a **card**, not as chat history. Three reasons:

1. **A card survives the session.** Chat context does not. The person picking this up on Thursday did
   not see Monday's conversation.
2. **A card is auditable.** You can look at a stalled deal and read, in order, every decision that got
   it there and who made each one.
3. **A card forces the sender to finish thinking.** Most bad handoffs are not wrong, they are vague.
   The required fields below are the ones people skip when they are in a hurry, which is exactly when
   the handoff breaks.

Cards are markdown because a human has to read them under time pressure. The header block is
structured because a script has to check them.

---

## The format

<!-- validator: skip -- this is the blank template, not a real card -->

````
--- HANDOFF ---
from:       00_orchestrator
to:         01_prospect_qualifier
case:       northwind-logistics
owner:      [name from _shared/roster.md]
date:       2026-05-04
confidence: medium
state:      active
--- END ---

SUMMARY
Two or three sentences. What happened, what is being asked for, and why it is going to this
specialist. Written so someone who has never seen this case understands it in one read.

DETAILS
The structured facts the receiving specialist needs. Fields vary by route and are listed in each
folder's handoff.md. Anything not known yet is written as "not established", never guessed and
never left blank.

CONTEXT
The things that do not fit a field. Tone of the last call, who is actually deciding, history with
a competitor, the fact that the buyer sounded rushed. This is where judgment lives, and it is the
section that makes a card worth more than a database row.

EVIDENCE
Every external claim above, with a source and the date it was published or observed. One per line:
  - 40 headcount growth in eng, careers page, observed 2026-05-02
  - new VP Ops started Q1, company blog 2026-02-11
Claims with no line here are treated as unverified by the next specialist.

GAPS
What is missing or uncertain, and who should resolve it. At least one is required. A card with no
gaps has not been thought about, it has been rubber-stamped.

NEXT ACTION
Exactly one. Who does it, and by when. If you cannot name one action, the work is not ready to hand
off.
````

---

## Header fields

| Field | Rule |
|---|---|
| `from` / `to` | Folder names exactly as they appear on disk, or `external` for `from`, or `founder` for an escalation. A typo here is the most common validator failure. |
| `case` | Lowercase slug, stable for the life of the deal. Every card about the same deal shares it. This is what lets you reconstruct a history. |
| `owner` | The human on the roster who owns the relationship. Never a specialist. Work is done by specialists, but it is always owned by a person. |
| `date` | `YYYY-MM-DD`. The date the card was written. |
| `confidence` | `high` / `medium` / `low`. See below. |
| `state` | `active` / `hold` / `closed`. See below. A `hold` also requires `wake_on: YYYY-MM-DD`. |

---

## Confidence means completeness, not optimism

**Confidence describes whether the receiving specialist has enough information to act. It says
nothing about whether the deal is good.**

This distinction is borrowed and it is worth stating plainly, because blurring it is the single most
common way a handoff system rots. A thoroughly documented long-shot is `high`. A promising lead with
three unknowns is `medium`. If confidence starts drifting toward "how much I like this deal", it
stops carrying information and every card converges on `medium`.

- `high` : everything needed is present. Act on it.
- `medium` : gaps exist but do not block. Proceed, verify the gaps as you go.
- `low` : something material is unknown. Do not act on assumptions. Resolve or escalate first.

---

## Gaps come in three tiers

Every card names at least one gap. How you handle it depends on which tier it is.

1. **Resolvable.** The work continues; the gap gets answered along the way. Note it and move.
2. **Blocking.** The work cannot proceed. Send the card back with **exactly one question**. Not a
   list. One. A five-question return is how a handoff turns into a meeting, and the whole point of
   this system is that it does not require a meeting. If one answer is genuinely not enough,
   escalate instead of asking twice.
3. **Ambiguous.** The information exists but conflicts or is stale. Proceed at `medium` or `low` and
   say so in EVIDENCE. Never silently pick the more convenient version.

---

## Every external claim carries a source and a date

The EVIDENCE section is not optional formality. Two failure modes make it necessary:

- **Fabrication.** A specialist that cannot find a fact will, unprompted, produce a plausible one.
  A claim with no source line is not a fact, it is a guess wearing a fact's clothes.
- **Staleness.** A funding round from 2023 and one from last month justify very different outreach.
  Undated claims lose the difference, and undated claims are the ones that age worst.

If a claim cannot get a source and a date, either drop it or move it to GAPS. Do not promote it to
DETAILS and hope.

---

## Paused work: `hold` is not `closed`

These are different states and conflating them loses real money.

- `closed` : the case is over. They said no, it is signed, the deal died. Terminal.
- `hold` : still live, temporarily unreachable. Parental leave, "circle back after our fiscal year",
  a reorg in progress. **Requires `wake_on:`.**

Using `closed` for a pause asserts something that did not happen and, worse, leaves no date, so the
pause only ends if a human happens to remember it. That is not a system, that is luck.

**A `hold` does not auto-resume.** On its `wake_on` date the card surfaces as due and waits for a
person to reopen it deliberately. Someone back from three weeks of leave should get a human note, not
whatever automated step came due while they were gone. `validate_handoff.py` reports an expired hold
as an error, so a forgotten pause cannot quietly become a dead account.

---

## Back-handoffs are normal traffic

Work moves backwards constantly. Research comes back thin, a qualified lead turns out to be the wrong
buyer, a coordinator finds a deadline that needs a client email. None of these are failures.

A back-handoff is an ordinary card with `from` and `to` reversed. The accumulated cards on a case,
read top to bottom, are its history. That is a feature. Do not clean them up.

---

## Pulling an item from a batch

When a specialist removes something from a batch of work, **comment it out in place with a dated
reason. Never delete the line.**

```
# northwind-logistics  PULLED 2026-05-04: contact on the card no longer at the company
#   (LinkedIn, checked today). Needs a new champion before anything sends.
```

The deletion loses the reason, and the reason is the entire value. Three weeks later the only
question anyone asks is "why did we skip this one", and a missing line cannot answer it.

---

## Escalating to the founder

Any specialist may escalate directly. Use a normal card with `to: founder` and the reason as the
first line of SUMMARY. Escalate when:

- Confidence is `low` and one question will not fix it
- There is legal, contractual, or liability exposure
- An active relationship is at risk
- The decision commits money or headcount
- Two specialists disagree and both have a defensible read

Escalation is cheap. A wrong autonomous decision on any of the above is not.

---

## What the gate checks

`py validate_handoff.py <file-or-directory>` and it exits non-zero if any card:

- is missing a header field, or uses a value outside the allowed set
- names a `from`/`to` folder that does not exist on disk
- has a malformed or impossible date
- is `state: hold` with no `wake_on`, or has a `wake_on` in the past
- is missing any of the six required sections
- has an empty GAPS section
- has more than one NEXT ACTION
- has EVIDENCE lines with no date

Run it before you pass work on. A rule that is not enforced is a rule that is already being broken.

### Exempting a card on purpose

Blank templates and deliberately-broken teaching examples should not fail the gate. Put this on the
line above the card and the validator skips it:

```
<!-- validator: skip -- reason it is exempt -->
```

Use it sparingly and always say why. The template at the top of this file carries one, because a
template full of square brackets is exactly what the gate is supposed to reject everywhere else.
