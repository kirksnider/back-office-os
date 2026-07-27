# 04_pipeline_coordinator — examples

Three interactions: a batch that failed validation and was stopped, a hold handled correctly, and a
risk flag raised early enough to matter.

All names, companies and situations are invented.

---

## Example 1: the batch that did not go

**The operation:** 22 follow-up messages due, drafted, approved, queued to go out Tuesday morning.

**The check, run before anything was written:**

```
batch check: 22 items
  PULL  arbor-health-group   state is hold (wake 2030-09-15), not due
  PULL  keslow-manufacturing replied 2026-06-01, this would land on a live conversation
  PULL  vantage-partners     recipient email differs from the one on the current card
  PULL  fieldline-logistics  already in the sent record for this step, would duplicate
  WARN  9 of 22 subject lines open with the same four words
  18 of 22 clear. 4 pulled. STOP: fix and re-run.
```

**What happened next:** nothing was sent. Four rows pulled with reasons, the subject-line warning
sent back to drafting, and the batch re-run the following morning at 18 items.

**Why not send the 18 and sort out the 4 later:** because "later" does not happen, and because the
subject-line warning applied to nine of the eighteen that would have gone. Sending first and fixing
after would have put nine near-identical subjects into the world, which cannot be recalled.

**The one that mattered most** was `keslow-manufacturing`. That person replied ten days earlier. A
follow-up landing on a live conversation is the error customers actually notice, and it reads as
exactly what it is: nobody is paying attention. It was caught because the check re-derived state at
the moment of acting rather than trusting the queue built the day before.

**The pulled rows, written the way the rule requires:**

```
# arbor-health-group    PULLED 2026-06-02: on hold until the fiscal turn, not due. Correct behavior,
#   not an error. It surfaced because the queue was built before the hold was applied.
# keslow-manufacturing  PULLED 2026-06-02: replied 2026-06-01, sequence should have stopped on the
#   reply and did not. Root cause worth looking at, this is the second time.
# vantage-partners      PULLED 2026-06-02: draft addresses an old email. Contact was corrected on the
#   card after drafting. Re-draft against the current address, do not edit the queued message.
# fieldline-logistics   PULLED 2026-06-02: already recorded as sent for this step. Duplicate.
```

Note the second one carries a root-cause observation. Two occurrences of the same class of failure is
the point at which it stops being an incident and becomes a defect in the process.

---

## Example 2: a hold, handled properly

Continuing `arbor-health-group`, held by the qualifier until the prospect's fiscal year turns.

--- HANDOFF ---
from:       04_pipeline_coordinator
to:         03_outreach_drafting
case:       arbor-health-group
owner:      priya
date:       2026-06-02
confidence: high
state:      hold
wake_on:    2030-09-15
--- END ---

SUMMARY
Confirming this case is parked correctly and pre-staging what happens when it wakes. It is out of
every active queue until the wake date. Flagging now what the waking message needs to be, so the
person who picks this up is not starting cold.

DETAILS
- Case: arbor-health-group
- State: hold
- Owner: priya
- Next action: reopen ahead of the fiscal turn, per the wake date
- Outstanding: nothing owed by either side
- Deadlines: their fiscal year turns in October, which is the entire reason for the hold
- Risk: low while held. The real risk is waking it with an automated touch instead of a human one

CONTEXT
The champion volunteered the budget constraint without being pushed, which earns a human note rather
than a sequence step when this wakes. Anyone reopening this should read the qualifier's card first,
because the relationship is better than the pipeline stage suggests.

Do not let this rejoin an automated cadence on the wake date. That is exactly the outcome the hold
rule exists to prevent: someone who was straight with us getting a canned message as their reward.

EVIDENCE
- fiscal year turns in October, stated by the champion 2026-05-19

GAPS
No budget figure and no contact with the CFO, both deliberately deferred. Also unknown whether the
champion is still in seat at wake time, which should be checked before anything sends.

NEXT ACTION
Priya writes a personal note ahead of the fiscal turn, per the wake date on this card.

**Three things this card does that a `closed` would not:** it keeps a date, it keeps the reasoning,
and it keeps the relationship context. A closed case with "not now" in the reason field loses all
three, and in nine months nobody remembers there was a good conversation here.

---

## Example 3: the risk flag, three weeks early

**The situation:** a signed deal, implementation underway, client launch scheduled for October 1.

**What I noticed on a routine queue review:** the client owed us system access on May 20. It was
June 2 and it had not arrived. Nobody had chased it, because each individual week it seemed fine.

**Why this was worth flagging immediately rather than at the deadline:** the access is upstream of a
four-week integration. Every day it slips moves the launch one day. On June 2 there were 17 working
days of margin. Nobody was going to notice until August, at which point there would be none, and the
conversation would be about blame rather than about scheduling.

--- HANDOFF ---
from:       04_pipeline_coordinator
to:         founder
case:       linden-retail
owner:      dana
date:       2026-06-02
confidence: high
state:      active
--- END ---

SUMMARY
Raising a slip 17 working days before it becomes unrecoverable. Client system access was due May 20
and has not arrived. It gates a four-week integration ahead of their October 1 launch. Nobody has
chased it.

DETAILS
- Case: linden-retail
- State: active
- Owner: dana
- Next action: dana asks their project lead for a date on access, this week
- Outstanding: system access, owed by the client since 2026-05-20, 13 days late
- Deadlines: integration needs 4 weeks, client launch 2026-10-01, so access must land by 2026-08-25
  at the absolute latest
- Risk: the launch date slips. Becomes unrecoverable around 2026-08-25. Prevented by getting a
  committed access date now, while the ask is small

CONTEXT
Nobody has chased this, which is the actual finding. It has been late for two weeks and did not
surface because no single week looked alarming. That is the pattern this review is for.

Their project lead has been responsive on everything else, so the likeliest explanation is an
internal approval they have not mentioned rather than disinterest. Worth asking in a way that lets
them say so without it being a confession.

EVIDENCE
- access due 2026-05-20 per the signed implementation schedule, dated 2026-04-28

GAPS
We do not know why it is late, and the answer changes the response entirely. An internal security
review is a different problem from a forgotten task.

NEXT ACTION
Dana asks their project lead for a committed access date, by 2026-06-05.

**Note that the risk line names all three required parts:** what goes wrong, when it becomes
unrecoverable, and what prevents it. Without the third it would be a complaint.

---

## The pattern across all three

All three are the same act: **looking, on a schedule, at things that are not announcing themselves.**

The batch failure, the hold, and the slipped deliverable were all invisible from inside any single
day's work. None generated an alert. Each was found by a standing review asking what is due, what is
late, and what has quietly stopped moving.
