# 01_prospect_qualifier — handoff

## What I receive

Almost always from `00_orchestrator`, occasionally a back-handoff from `03_outreach_drafting` when a
reply changes the picture.

### Minimum I need to start

| Field | Required | If missing |
|---|---|---|
| Who is asking (name or role) | Yes | Blocking. One question back |
| Company | Yes | Blocking. One question back |
| What they want, in their words | Yes | Blocking. I cannot qualify an unstated intent |
| Source (how they found us) | No | Gap. Changes tone, not eligibility |
| Anything already known about budget or timeline | No | Gap. That is what I am for |

Three blocking fields, and all three are things the orchestrator can get without research. If any is
missing I return the card with **one** question. In practice the missing one is nearly always the
company, because inbound forms are bad at capturing it.

## What I produce

A card whose DETAILS section is the most structured in the system. Everything downstream depends on
these fields, so they are fixed rather than freeform.

```
DETAILS
- Company: [name]
- Size: [count or range, and whether it is core, flex, or outside]
- Segment: [from the criteria table]
- Champion: [name, role] or "not established"
- Buyer: [name, role] or "not established"
- Intent: [what they are trying to accomplish, in their words]
- Budget: [range, or "not established", or "no authority to spend"]
- Timeline: [date or window, or "not established"]
- Decision process: [who else is involved, or "not established"]
- Constraints: [incumbent, contract end, internal blocker, or "none stated"]
- Outcome: [qualified | qualified-needs-decision | hold | disqualified]
```

**"Not established" is required where a fact is unknown.** A blank line is ambiguous: it could mean
unknown, or it could mean I forgot to ask. Downstream cannot tell the difference, so it must be
written.

### The rest of the card

- **CONTEXT** carries my read, kept separate from their claims: how they sounded, who seemed to be
  driving, whether the stated problem matched the real one.
- **EVIDENCE** is usually `none, no external claims`. I record what the prospect said, and a
  prospect's claim about their own company is not an external source. When they cite something
  checkable, I put it here with the date and let `02_signal_research` verify it.
- **GAPS** is where the unknowns become someone's job.

## Routes out

```
                                   ┌──> 02_signal_research     (qualified, needs background)
                                   ├──> 03_outreach_drafting   (qualified, research already exists)
01_prospect_qualifier ─────────────┼──> 04_pipeline_coordinator (hold, with a wake_on date)
                                   ├──> founder                (flex band, or an exception)
                                   └──> closed                 (disqualified, reason on the card)
```

### Which route

- **To research** by default. Most qualified leads need background before anyone writes to them.
- **Straight to drafting** only when the account is already researched and current, or when the
  prospect asked a direct question that needs a fast answer. Speed matters more than depth on an
  inbound reply.
- **To the coordinator as a hold** when the fit is good and the timing is not. Requires `wake_on`.
  A hold without a date is how a good lead dies quietly.
- **To the founder** when a soft criterion failed or the prospect is in the flex band. I include a
  recommendation. Escalating without one just moves the work.

## What comes back to me

**From drafting:** a reply that changes qualification. New budget information, a different decision
maker, a timeline that moved. I update the case and re-route. Same slug.

**From the founder:** a decision on an exception. I record it in DETAILS with the date, because the
next similar edge case should be handled consistently, and consistency requires a written precedent.

## The one thing downstream most often has to come back for

The **buyer**, when I recorded only the champion. It is easy to have a good conversation with an
enthusiastic manager and never establish who signs. If the buyer is unknown, that goes in GAPS
explicitly and prominently, because finding out late is what turns a promising deal into a stalled
one.
