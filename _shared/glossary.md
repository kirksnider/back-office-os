# Glossary

Shared vocabulary. Specialists use these words with these meanings, and a new team member can read
this page and follow any card in the system.

Add your own market's terms at the bottom. Terms above the line are structural and should not be
redefined, because the specialists' rules depend on them.

---

## Structural terms

**Case** — one deal or relationship, tracked from first contact to closed. Identified by a stable
lowercase slug that never changes, even if the company renames itself.

**Card** — a handoff. The unit of work transfer. See `handoff-card.md`.

**Specialist** — one numbered folder. Owns one stage. Does not do another specialist's job, even
when it would be faster.

**Owner** — the human responsible for the relationship. Specialists do work; owners own outcomes.
Every card names one.

**Champion** — the person inside the target company who feels the problem day to day. Usually not
the person who signs.

**Buyer** — the person who can spend the money. Usually hears about the problem secondhand.

**Signal** — a dated, sourced event suggesting now is a better time to reach out than last quarter.
Leadership changes, funding, expansion, reorganization. A signal without a date is not a signal.

**Qualified** — meets the written criteria in `01_prospect_qualifier/rules.md`. Not a feeling. If you
find yourself arguing that something is qualified, it is not.

**Gate** — a check that stops work. Gates fail closed: if a gate cannot confirm something is safe,
it blocks. See `validate_handoff.py`.

**Batch** — a group of items processed together in one pass. Batches are validated whole before any
of them is acted on. See the partial-write rule in `04_pipeline_coordinator/rules.md`.

**Hold** — live but temporarily unreachable, with a wake date. Not the same as closed. See
`handoff-card.md`.

**Escalation** — a card routed to the founder because a specialist should not decide it alone.

---

## Confidence

**High / Medium / Low** — describes how complete the information is, never how good the deal is.
This is defined in full in `handoff-card.md` and it is the definition most likely to drift. When in
doubt, re-read it.

---

## Your market's terms

Add below. Keep definitions to one or two lines. The test is whether a new hire could read the
definition and correctly interpret a card that uses the word.

**[INPUT: term]** — [INPUT: definition]

**[INPUT: term]** — [INPUT: definition]

Suggested things to define here: your pricing tiers, your stage names if they differ from this
repo's, any acronym your team says out loud, the names of the systems you use, and any word your
industry uses differently from ordinary English.
