# Team roster (TEMPLATE)

**This is the template. Copy it to `roster.md` and fill it in. `roster.md` is gitignored.**

The roster is one of only three files you must fill in before the system works. Specialists read it
to know who owns what, who to route work to, and whose voice to write in.

Keep it short. A roster nobody updates is worse than no roster, because specialists will route work
to someone who left.

---

## How to fill this in

One block per person. Delete the examples. The fields marked **required** are read by specialists;
the rest are for humans.

```
### [Full name]
- **Handle:** [short lowercase id used in card `owner:` fields]   <- required, must be unique
- **Role:** [what they own]                                        <- required
- **Owns:** [segments, accounts, or stages routed to them by default]  <- required
- **Capacity:** [rough load. "full", "has room", "ramping"]        <- required
- **Voice:** [3 to 5 words. How their writing actually sounds]
- **Do not route:** [anything that should never go to them]
```

---

## Worked example (delete this section)

### Dana Reyes
- **Handle:** dana
- **Role:** Founder. Final approval on anything that leaves the company.
- **Owns:** All deals over [INPUT: your escalation threshold]. Partnerships. Pricing exceptions.
- **Capacity:** full
- **Voice:** direct, short sentences, no hedging
- **Do not route:** routine research, first-draft anything

### Sam Okonkwo
- **Handle:** sam
- **Role:** Senior operator. Five years in seat.
- **Owns:** Inbound from [INPUT: segment], renewals, anything technical
- **Capacity:** has room
- **Voice:** warm, asks a lot of questions, uses examples
- **Do not route:** nothing

### Priya Raman
- **Handle:** priya
- **Role:** Operator, joined [INPUT: date]. Still ramping.
- **Owns:** Outbound follow-up, research briefs
- **Capacity:** ramping
- **Voice:** careful, slightly formal, improving
- **Do not route:** escalations, pricing conversations, at-risk accounts

---

## The ramping rule

Anyone marked `ramping` gets work routed to them **with the reasoning attached, not just the task.**
A card to a ramping person includes a line in CONTEXT explaining why this specialist and this
approach, so the work doubles as training.

This is the single highest-leverage thing in the roster. New people become useful faster by reading
decisions than by reading documentation, and a system that hands them decisions is a system that
trains them for free.

## Coverage

- Every stage in the pipeline needs a named owner. If a stage has none, work stops there silently.
- If someone is out, reassign explicitly. Do not let cards accumulate against an absent owner.
- `capacity: full` is a routing signal, not a status update. The orchestrator reads it and routes
  elsewhere.
