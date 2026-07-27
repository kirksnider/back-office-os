# 05_verifier — examples

Three interactions: a SPLIT that resolved a contradiction, a batch-level FLAG that no per-item check
could have found, and a case where the correct answer was to clear something that looked suspicious.

All names, companies and situations are invented.

---

## Example 1: SPLIT, and the title contradiction

Checking `fieldline-logistics`, submitted by research before a first touch.

**Claims submitted, stated separately as required:**

1. A new VP of Operations started in March 2026.
2. Dana Whitfield is the buyer.
3. Marcus Vance is the Director of Operations and our champion.
4. The incumbent scheduling contract ends September 30, 2026.

**Lens 1, timing and source.** Claim 1 is sourced to the company newsroom with a publication date,
which is primary and current. Pass.

**Lens 2, data and reachability.** Here is the problem. The qualification card lists Dana Whitfield
as **COO**. The newsroom lists her as **VP Operations**, appointed March 2026. Those are different
seats, and the research brief carried both without resolving it.

Checked directly: the company team page lists Dana Whitfield as VP Operations. There is no COO listed
anywhere. The likely explanation is that the champion referred to her loosely on a call and the
qualifier wrote down what he said.

This matters more than a title nitpick. If she is VP Operations rather than COO, she may not be the
person who signs, and the buyer seat is then **unknown**, not identified.

Claim 3 verified against the team page, current. Claim 4 is single-sourced to the champion himself
and could not be independently confirmed, which is noted rather than objected to. It is normal for a
contract date to be unverifiable from outside.

**Lens 3, fit and consequence.** The action is one email to a champion. If the buyer's title is
wrong, the cost is low, because the message is not addressed to her. Recoverable. No objection.

**One material objection, so: SPLIT.**

--- HANDOFF ---
from:       05_verifier
to:         02_signal_research
case:       fieldline-logistics
owner:      priya
date:       2026-05-13
confidence: high
state:      active
--- END ---

SUMMARY
SPLIT. The signal and the champion both hold up. One objection: Dana Whitfield is recorded as COO on
the qualification card and as VP Operations everywhere I can check, which means the buyer seat is
actually unidentified rather than confirmed. Proceed with the champion touch, correct the record.

DETAILS
- Item: fieldline-logistics research brief
- Verdict: SPLIT
- Lens 1 timing and source: pass. New VP Operations is primary-sourced and dated
- Lens 2 data and reachability: objection. Dana Whitfield appears as COO on the qualifier card and as
  VP Operations on both the newsroom and the team page. No COO is listed anywhere. The buyer seat
  should be treated as not established
- Lens 3 fit and consequence: pass. The action is one email to the champion, and it is recoverable
- Objections: 1
- Could not check: the September 30 contract end date. Single-sourced to the champion, not
  independently verifiable from outside. Treat as his claim, not as fact
- Recommendation: proceed with the champion touch. Correct the buyer field to not established, and
  find out who actually signs before anything is addressed upward

CONTEXT
Worth noticing how this got in. Nobody made an error exactly. The champion said "Dana" without a
title, the qualifier inferred COO reasonably, and research recorded both without noticing they
conflicted. The brief was honest and still carried a wrong fact forward.

That is the ordinary way these things happen, and it is why a second reader exists.

EVIDENCE
- Dana Whitfield named VP Operations, company newsroom, published 2026-03-09
- Dana Whitfield listed as VP Operations, company team page, observed 2026-05-13
- no COO listed on the team page, observed 2026-05-13

GAPS
Who signs is now genuinely unknown. Could be the VP Ops, could be a founder or CEO not listed on the
team page. Worth one question to the champion rather than more searching.

NEXT ACTION
Priya corrects the buyer field and asks the champion who owns the renewal decision, by 2026-05-15.

---

## Example 2: the batch FLAG that only exists in aggregate

**Submitted:** 24 drafted first-touch emails, all individually approved, ready to go.

**Per-item checks:** 24 of 24 passed. Every message named a dated signal, cited a real source,
addressed a person confirmed in seat, and passed its own swap test.

**Then I checked the batch as an object**, and read the subject lines as a list:

```
  A Clear Read on Operations
  A Clear Read Before Renewal
  A Clear Read on Your Q3 Planning
  A Clear Read on Scheduling
  A Clear Read Before September
  ... 15 of 24 opening with "A Clear Read"
```

**Nobody did anything wrong.** The drafting template used "A Clear Read on X" as its worked example,
and each draft, written independently, reached for the example that was sitting right there. Every
individual choice was reasonable. The aggregate is obviously machine-generated, and if these go out
in one morning they look exactly like what they are.

**Two of three lenses objected**, so: FLAG.

- Lens 1 passed. Signals and sources are fine.
- Lens 2 objected. 15 of 24 sharing a subject stem is a deliverability signal and a pattern a
  recipient can spot if two of them talk.
- Lens 3 objected. Sending is not reversible. Once these are in inboxes they cannot be recalled, and
  the cost lands on the accounts we care most about.

**Recommendation:** hold the batch, return to drafting for subject variety, cap at three alike, and
change the template's worked example so this does not recur.

**The last part is the important one.** Fixing 15 subject lines fixes today. Changing the example in
the template fixes the cause. Otherwise the same batch appears next month, assembled by different
people acting reasonably.

**What I did not do:** delete anything, edit a single subject line, or send the 9 that were fine. Not
my job, and splitting the batch would have produced exactly the partial write the coordinator's rules
exist to prevent.

---

## Example 3: cleared, despite looking wrong

**Submitted:** a prospect flagged internally as suspicious. 180 person company, recently acquired by
a private equity firm, headquartered outside our usual region, and structured as a subsidiary of a
larger holding company.

Four unusual attributes. A naive check flags this immediately.

**Lens 1, timing and source.** The acquisition is dated, primary-sourced to the PE firm's own
announcement, and three months old. Pass.

**Lens 2, data and reachability.** The company is real, the domain resolves and belongs to them, the
champion is confirmed in seat as of today, and the email pattern matches two other confirmed
addresses at the same domain. Pass.

**Lens 3, fit and consequence.** 180 people is inside the core band. The segment matches. And the PE
acquisition is not a problem, it is the reason to reach out: new sponsors routinely mandate an
operational review in the first year.

**Zero objections. CLEAR.**

**Why this example is here.** Every attribute that made this look suspicious is on the calibration
list in `rules.md`, and every one of them is ordinary. PE ownership, subsidiary structure, unusual
geography, recent acquisition. A verifier that flags these has not found a problem, it has found
something unfamiliar, and it will be overridden.

The third override is the dangerous one, because after it people stop reading the flags. Then the
gate is decorative, everyone believes the work is checked, and nobody is checking.

**The finding I wrote:**

> CLEAR. All four attributes that prompted the concern are on the calibration exclusion list. None of
> them is evidence that any specific claim is false or that any specific action is unsafe. The PE
> acquisition is a supporting signal rather than a risk. No objections on any lens.

---

## The pattern across all three

Example 1 caught a wrong fact that nobody put there deliberately. Example 2 caught a defect that did
not exist in any individual item. Example 3 refused to flag something merely unusual.

The job is not to be suspicious. It is to be **specific**: to say which claim is false, or which
action is unsafe, and to stay quiet when the honest answer is neither.
