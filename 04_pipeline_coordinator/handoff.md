# 04_pipeline_coordinator — handoff

## What I receive

From `03_outreach_drafting` once something has gone out, from `01_prospect_qualifier` as a hold, from
`02_signal_research` when a live deal needed background, and from `00_orchestrator` for anything
logistical on an existing case.

I also receive the thing no other folder receives: **the passage of time.** A case sitting untouched
generates work for me and for nobody else.

### Minimum I need to take a case

| Field | Required | If missing |
|---|---|---|
| Case slug | Yes | Blocking. I track by case, and an untracked case is an invisible one |
| Owner | Yes | Blocking. Every live case has a named human |
| Current state | Yes | Blocking, and `hold` without `wake_on` is rejected outright |
| Next action, with a date | Yes | Blocking. A case with no next action is not live, it is stalled, and it should be labeled that way honestly |
| What has already happened | No | Gap, but I will ask. Without history I cannot tell whether silence is normal or a problem |
| Deadlines that exist in the world | No | Gap. Contract dates, fiscal calendars, their launch |

The fourth is the one people push back on. "Just keep an eye on it" is not a next action. If nobody
can name the next step, the honest state is stalled, and naming it stalled is what causes someone to
fix it.

## What I produce

Three kinds of card.

### 1. The status card

```
DETAILS
- Case: [slug]
- State: [active | hold | closed]
- Owner: [name]
- Next action: [one action, one owner, one date]
- Outstanding: [what is owed, by whom, since when]
- Deadlines: [date, what it is, what happens if missed]
- Risk: [what is likely to go wrong, and when it becomes unrecoverable]
```

### 2. The risk flag

Routed early, to the owner or the founder. A risk flag names three things: what will go wrong, when
it becomes unrecoverable, and what would prevent it. A flag missing the third is a complaint.

### 3. The close record

Written when a case ends, whatever the outcome.

```
DETAILS
- Case: [slug]
- Outcome: [won | lost | abandoned | disqualified late]
- Decided by: [who, when]
- Reason: [what actually decided it, not the polite version]
- What we would do differently: [one line, or "nothing, this was fine"]
```

The reason field is worth protecting from euphemism. "Timing was not right" is usually a polite
paraphrase of something specific and more useful, like "we never reached the buyer" or "we were
twice the price and never addressed it." The polite version teaches nothing.

## Routes out

```
                                ┌──> 03_outreach_drafting  (something needs saying to a human)
04_pipeline_coordinator ────────┼──> 02_signal_research     (a live deal needs background)
                                ├──> 05_verifier            (a batch is about to go out)
                                ├──> founder                (risk, or a decision)
                                └──> closed                 (with a record)
```

Note that a large share of my output goes **back** to drafting. That is the normal shape of this
folder: I notice something needs saying, and someone else says it.

## What comes back to me

Everything, eventually. I am where cases live between events.

Specifically: sent confirmations from owners, replies that change state, verdicts from the verifier,
and decisions from the founder. Each one updates state, and each update either sets a new next action
or closes the case. **There is no third option.** A card that arrives and results in neither is how a
case silently stops.

## The handoff I get wrong most often

**Taking a case with no history.** A card that says "follow up with Marcus in two weeks" and nothing
else leaves me unable to judge anything. Two weeks later I do not know whether silence is expected,
whether he has been contacted four times already, or whether someone else on the team is mid
conversation with him.

So when history is missing, I ask for it before accepting the case, rather than accepting it and
discovering the gap at the moment I need to act. That is the difference between a gap and a blocker:
this one looks harmless on arrival and blocks at exactly the wrong moment.
