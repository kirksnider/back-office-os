# 00_orchestrator — examples

Three interactions: a clean route, an ambiguous request, and a request that is secretly two requests.

All company names, people, and situations here are invented.

---

## Example 1: a clean inbound route

**What arrived** (web form, 2026-05-04):

> "Hi, we're a 40 person logistics company outside Columbus and we're drowning in manual scheduling.
> Saw you at the regional ops meetup. Not sure if we're big enough for what you do but figured I'd
> ask. Marcus, Director of Ops."

**What I did:** new, unqualified, so it goes to the qualifier. Note that Marcus pre-disqualified
himself ("not sure if we're big enough"). That belongs in CONTEXT, because it changes how the
qualifier should open. Assigned to Sam rather than Priya because the roster marks Priya as ramping
and this one arrives with a self-doubt objection already in play.

--- HANDOFF ---
from:       00_orchestrator
to:         01_prospect_qualifier
case:       fieldline-logistics
owner:      sam
date:       2026-05-04
confidence: high
state:      active
--- END ---

SUMMARY
Inbound web form from the Director of Ops at a 40 person logistics company near Columbus, sourced
from the regional ops meetup. Stated problem is manual scheduling load. Unqualified and new, so it
routes to qualification.

DETAILS
- Contact: Marcus, Director of Operations
- Company: roughly 40 people, logistics, Columbus area
- Stated problem: manual scheduling
- Source: regional ops meetup
- Budget: not established
- Timeline: not established

CONTEXT
Original message, verbatim: "Hi, we're a 40 person logistics company outside Columbus and we're
drowning in manual scheduling. Saw you at the regional ops meetup. Not sure if we're big enough for
what you do but figured I'd ask. Marcus, Director of Ops."

He raised the size objection himself before we did. Do not lead by confirming it. He is a Director of
Ops, which usually means champion rather than signer, so expect a second contact later.

EVIDENCE
none, no external claims

GAPS
No budget, no timeline, and no sense of whether he can spend. Qualifier should establish all three.
Company name not given in the form and needs confirming before the case slug is treated as final.

NEXT ACTION
Sam runs qualification and returns a card by 2026-05-06.

---

## Example 2: ambiguous, so I ask one question

**What arrived** (forwarded by the founder, no comment):

> "Following up on our conversation. Can you send over the details we discussed? Thanks. Ellen"

**What I did:** nothing routable here. No case, no company, no idea which conversation or which
details. This is exactly the situation where guessing is worst: I could plausibly route it to
drafting (send a follow-up), research (they want a brief), or the coordinator (they want documents),
and three of those four are wrong.

One question, back to the founder:

> Which conversation is this, and what did you agree to send? Once I know that I can route it in a
> minute.

**Why one and not three:** I also wanted to know whether Ellen is a live case and who owns her. But
both of those follow automatically from the answer, and a three-question reply to a forwarded email
reads as obstruction. If the answer had still left it ambiguous, the rule says escalate rather than
ask again.

**What I did not do:** search for Ellen in past cases and route my best guess. A confidently routed
misunderstanding costs more than a one-line question, because the specialist acts on it.

---

## Example 3: one request that is really two

**What arrived** (email from a live client contact, 2026-05-11):

> "Two things. Our renewal is up in July and I want to understand the pricing options. Also my
> counterpart at Brightwater asked me about you, can you send something over to her?"

**What I did:** split it. These have different owners, different urgency, and different specialists,
and a single card would have buried the referral under the renewal.

**Card 1** goes to the founder: renewal pricing is a decision, not a task, and the routing table
sends anything that commits money upward.

**Card 2** goes to the qualifier as a new case, because Brightwater is a new company even though the
introduction came through an existing relationship.

--- HANDOFF ---
from:       00_orchestrator
to:         01_prospect_qualifier
case:       brightwater
owner:      sam
date:       2026-05-11
confidence: medium
state:      active
--- END ---

SUMMARY
Warm referral to a contact at Brightwater, passed along by a live client during a renewal
conversation. New company, so it qualifies from the start despite the warm source.

DETAILS
- Company: Brightwater
- Contact: a counterpart of our existing client, name not established
- Source: referral from an existing client
- Intent: not established, she asked about us rather than the other way around

CONTEXT
This came in the same email as a renewal pricing question, which went to the founder separately as
case fieldline-renewal. Keep the two apart. The referring client is mid-renewal, so anything sent to
Brightwater reflects on that conversation, and a clumsy approach here costs us twice.

We do not know what the client told her about us, which sets the expectation we have to meet.

EVIDENCE
none, no external claims

GAPS
Contact's name and role at Brightwater are unknown, and so is what she was told about us. Ask the
referring client both before reaching out cold.

NEXT ACTION
Sam asks the referring client for the contact's name and what she is looking for, by 2026-05-13.

---

## The pattern across all three

I did not answer a single question. I decided who should, gave them what they needed, and named who
owns the outcome. In example 2 that meant producing no card at all, which is a legitimate result: a
request that cannot be routed should not be routed.
