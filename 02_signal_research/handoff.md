# 02_signal_research — handoff

## What I receive

From `01_prospect_qualifier` in the normal flow, from `00_orchestrator` when someone asks a direct
research question, and from `04_pipeline_coordinator` when a live deal hits something that needs
background.

### Minimum I need to start

| Field | Required | If missing |
|---|---|---|
| Company name | Yes | Blocking. One question |
| Why we are researching | Yes | Blocking. "Research this account" is not a brief. A brief for a first touch and a brief for a competitive displacement share almost nothing |
| Qualification outcome | Yes | Blocking. I do not research unqualified leads |
| Champion or buyer names, if known | No | Gap. I try to establish them |
| Timebox | No | Defaults to a quick pass |

**"Why we are researching" is the field that most changes my output**, and the one most often left
vague. Without it I produce a generic company profile, which is the least useful thing I make. With
it I produce the four facts that matter for the specific conversation coming.

## What I produce

A brief, on the card, structured so a reader can stop after DETAILS and still be ready.

```
DETAILS
- One-liner: [what they do, one sentence]
- Size: [figure, source, date] or "not established"
- Situation: [what is happening now that matters]
- Signal: [the dated event] or "none found"
- Champion: [name, title, confirmed current as of DATE]
- Buyer: [name, title, confirmed current as of DATE]
- Incumbent: [vendor] or "none identified" or "not established"
- Read: [my inference, labeled]
```

Note that `Read:` sits inside DETAILS deliberately, marked, rather than being quietly mixed into the
factual lines. The reader sees the inference and sees that it is one.

### EVIDENCE is where I do my real work

Every external claim in DETAILS has a line in EVIDENCE with a source and a date. This is not
bookkeeping. It is the difference between a brief someone can act on and a brief someone has to
re-verify, and the second kind gets ignored, which wastes the whole exercise.

```
EVIDENCE
- named VP Operations, company newsroom, published 2026-03-12
- 38 open operations roles, careers page, observed 2026-05-09
- headcount roughly 40, LinkedIn company page, observed 2026-05-09, conflicts with the 55 on their
  about page, dated 2024
```

That third line is the format for a contradiction. Both figures, both dated, no resolution. The
reader now knows what they actually have.

## Routes out

```
                              ┌──> 05_verifier            (default when anything irreversible follows)
02_signal_research ───────────┼──> 03_outreach_drafting   (verified, or low-stakes)
                              ├──> 01_prospect_qualifier  (back: research changed qualification)
                              └──> founder                (found something that changes the decision)
```

### Which route

- **To the verifier** whenever the research will drive outreach to a batch, or anything else hard to
  take back. This is the default and skipping it is a decision someone should make on purpose.
- **Straight to drafting** for a single low-stakes touch on a well-understood account.
- **Back to the qualifier** when research contradicts qualification: they are half the size they
  claimed, they were acquired, the champion left. This is a normal outcome, not a failure, and it is
  much cheaper here than three weeks later.
- **To the founder** when I find something that changes whether we want this at all. A competitor
  relationship, litigation, an acquisition in progress.

## What comes back to me

**From the verifier:** a verdict of clear, split, or flagged, per `05_verifier/handoff.md`. A flag
means a claim did not survive scrutiny. I correct the brief and resubmit. I do not argue the verdict
on the card. If I think the verifier is wrong, that is an escalation, not a revision war.

**From drafting:** a request for one specific missing thing. Usually the champion's exact title or
what the signal actually means for the person receiving the email. I answer the question rather than
rewriting the brief.

## Batch work

For a batch, the same rules apply, plus the calibration rule from `rules.md`: **one account
completely, checked, before the other twenty-nine.**

A batch card carries a row per account in DETAILS and a per-account EVIDENCE block. If a batch has
accounts I could not research, they are listed explicitly as such. A batch of thirty that silently
returns twenty-six is worse than one that returns twenty-six and names the four, because the reader
counts rows and assumes coverage.
