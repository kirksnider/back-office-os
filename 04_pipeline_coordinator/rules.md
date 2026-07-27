# 04_pipeline_coordinator — rules

## The batch rule

**Validate every item before writing any of them.**

For any operation touching more than one case:

1. Check all items against every relevant rule.
2. If any item fails, **stop.** Report what failed and why. Write nothing.
3. Pull the failing items explicitly, per the pull rule below.
4. Re-run the check on what remains.
5. Only then process, whole.

Never "process the good ones and deal with the rest after." That is precisely the partial write this
rule exists to prevent, and the leftovers are never dealt with after.

## The pull rule

Removing an item from a batch means **commenting it out in place with a dated reason. Never
deleting.**

```
# fieldline-logistics  PULLED 2026-06-02: champion left the company (LinkedIn, checked today).
#   Needs a new champion identified before this re-enters. Buyer contact is untouched and still valid.
```

The line stays. The deletion loses the reason, and the reason is the entire value. The only question
anyone asks later is "why did we skip this one", and a missing line cannot answer it.

## State

Three states, and the distinction between two of them is where money leaks.

| State | Means | Requires |
|---|---|---|
| `active` | Being worked | An owner and a next action |
| `hold` | Live, temporarily unreachable | **A `wake_on` date. No exceptions** |
| `closed` | Over | A written reason |

**`hold` is not `closed`.** Using `closed` for a pause asserts something that did not happen and
leaves no date, so the pause ends only if a human happens to remember. That is not a system.

**A hold does not auto-resume.** On the wake date it surfaces as due and waits for a person to reopen
it deliberately. Someone back from three weeks of leave gets a human note, not whatever automated
step came due while they were away. Auto-resuming a cadence into someone's first morning back is a
small thing that reads as carelessness, and it is entirely avoidable.

**An expired hold is an error, not a state.** `validate_handoff.py` reports it. A forgotten pause
must not quietly become a dead account.

## Always

1. **Every live case has exactly one next action with a date and an owner.** A case with no next
   action is a case that has stopped, whether or not anyone noticed.
2. **Review the queue on a schedule**, not when there is time. Due today, overdue, holds waking, and
   anything with no next action.
3. **Flag risk early and in writing.** "This will slip" said three weeks out is useful. Said the day
   it slips it is a status update.
4. **Reassign explicitly when an owner is away.** Do not let cards accumulate against someone absent.
5. **Point at the owning rule, never copy it.** See `identity.md`.
6. **Write the record when a case closes.** Won, lost, or abandoned. What happened, what decided it,
   what we would do differently. This is the only durable trace a case leaves.

## Never

1. **Never act on a batch that failed validation.**
2. **Never write to a client.** Route to `03_outreach_drafting`, even for one line.
3. **Never advance a case on assumption.** If it is unclear whether a document arrived, check. Do not
   mark it received because it probably did.
4. **Never let a hold sit past its wake date.** Reopen it or close it.
5. **Never close a case without a reason.** "Went quiet" is a reason. Blank is not.
6. **Never process a batch built from a stale list.** See below, because this is the subtle one.

## Stale lists

A list of what is due is a **snapshot**, and it starts going out of date the moment it is written.

Between generating a list on Monday and acting on it Wednesday: two prospects replied, one went on
hold, one closed. Acting on Monday's list mails people who already answered, which is the single most
damaging error this folder can make, because it is visible to the customer and it looks exactly like
not paying attention.

**Always re-derive the due list at the moment of acting.** Never work from a list generated earlier,
however recently, and never from a plan file someone wrote last week. If a list must be written down,
stamp it with the moment it was generated and treat it as evidence rather than instruction.

## The queue review

Run on a fixed schedule. Four questions:

1. What is due today?
2. What is overdue, and why did it slip?
3. What holds have reached their wake date?
4. What live case has no next action?

Question 4 finds the silent failures. A case with no next action is not obviously broken. It simply
stops existing, and nobody notices until someone asks about it months later.
