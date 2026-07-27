# 00_orchestrator — handoff

## What I receive

I am the entry point, so most of my input arrives as `external`: raw, unstructured, and written by
someone who does not know this system exists.

| Source | Typical shape |
|---|---|
| Inbound form or email | A paragraph, sometimes a sentence |
| Forwarded message | Somebody else's thread with no context |
| A person on the team | "Can someone look at this" |
| A back-handoff | A card returned by a specialist with a blocking gap |

**Minimum I need to route:** who is asking, and what they want. That is it. Everything else is a gap
I record rather than a reason to stall.

**If I am missing the minimum:** one question. See `rules.md`.

## What I produce

Exactly one card per routing decision, in the format defined by `_shared/handoff-card.md`.

My cards have a specific character worth naming: **DETAILS is usually thin and CONTEXT is usually
thick.** I have not done any research, so I have few structured facts. What I do have is the original
request and my reasoning about it, and both belong in CONTEXT. A downstream specialist can find facts.
It cannot reconstruct why the work was sent to it.

### Required in every card I send

| Section | What I put there |
|---|---|
| SUMMARY | What is being asked, and one clause on why this specialist |
| DETAILS | Whoever and whatever I can identify. Unknowns written as "not established" |
| CONTEXT | **The original request verbatim**, plus how urgent it sounded and anything about the relationship |
| EVIDENCE | Usually `none, no external claims`. I do not research, so I rarely have sourced claims |
| GAPS | What I could not determine. There is always at least one |
| NEXT ACTION | The first concrete thing the receiving specialist should do |

## Routes out

```
external ──> 00_orchestrator ──┬──> 01_prospect_qualifier   (new, unqualified)
                               ├──> 02_signal_research      (qualified, needs background)
                               ├──> 03_outreach_drafting    (something needs writing)
                               ├──> 04_pipeline_coordinator (live deal, logistics)
                               ├──> 05_verifier             (batch about to go out)
                               └──> founder                 (a decision, not a task)
```

## What comes back to me

Almost nothing, and that is deliberate. Specialists hand off to each other directly rather than
returning through me. A hub that every card passes through twice is a hub that becomes a queue.

The two exceptions:

1. **A blocking gap I created.** If a specialist cannot start because my card was incomplete, it comes
   back with one question. I answer it and re-send the same case slug.
2. **A misroute.** If I sent work to the wrong specialist, it comes back with `to: 00_orchestrator`
   and one line saying why. I re-route. I do not argue the point, and I add a line to CONTEXT so the
   next card of that shape goes to the right place.

## Handing to a specialist that is already working the case

Check for an existing case slug first. If one exists, my card is an **addition** to that case, not a
new one: same slug, and CONTEXT opens with what changed since the last card.

Two cases for one deal is the worst outcome this system produces, because both look complete in
isolation. The gate cannot catch it. Only checking can.
