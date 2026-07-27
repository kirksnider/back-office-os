# Back Office OS

A multi-specialist AI operating system for a small B2B team. Six specialists, one handoff format,
and a gate that fails the build when a handoff is sloppy.

Fill in three files and it runs. A new team member should be productive on day one, not after a
week of being told how things work around here.

---

## The idea, briefly

Most "AI for your team" setups are one enormous prompt that tries to do everything, so it does
nothing precisely and nobody can tell why it behaved the way it did.

This is the other approach. Each stage of the work is a folder. Each folder has a narrow job, its own
rules, and an explicit contract for what it receives and what it produces. Work moves between folders
as a **handoff card**, which is a short markdown document with a fixed shape.

The folders are the system. There is no application to install and no service to run.

**The part most systems like this get wrong:** the handoff format is documented, everyone agrees to
it, and then it quietly degrades, because nothing notices when a card goes out thin. So this repo
ships `validate_handoff.py`, which parses every card and exits non-zero on a bad one. A rule that is
not enforced is a rule that is already being broken.

```
$ py validate_handoff.py
handoff gate: 10 card(s) in 6 file(s)
all cards well formed.

$ py validate_handoff.py            # after someone gets sloppy
  FAIL  02_signal_research/examples.md:15  EVIDENCE claim has no date: raised a round recently
  FAIL  02_signal_research/examples.md:15  GAPS says 'none'; a card with no gaps has been
                                           rubber-stamped, not thought about
  FAIL  04_pipeline_coordinator/queue.md:8 hold expired on 2026-03-01; reopen it or close it
3 problem(s). Fix them before passing this work on.
```

That third failure is the one that pays for the whole repo. A deal parked "until they are ready" with
no wake date is money that leaks out of a pipeline silently, and nothing else in a normal workflow
ever surfaces it.

---

## Architecture

```
                            ┌─────────────────────┐
    any request ───────────>│   00_orchestrator   │  reads it, routes it, never does it
                            └──────────┬──────────┘
                                       │
          ┌────────────────┬───────────┼───────────┬──────────────────┐
          v                v           v           v                  v
  ┌───────────────┐ ┌─────────────┐ ┌──────────┐ ┌──────────────┐ ┌─────────┐
  │ 01_prospect   │ │ 02_signal   │ │ 03_out   │ │ 04_pipeline  │ │ founder │
  │   _qualifier  │ │  _research  │ │ reach    │ │ _coordinator │ │ decides │
  │               │ │             │ │ _drafting│ │              │ │         │
  │ fit, budget,  │ │ facts, with │ │ the      │ │ deadlines,   │ │ money,  │
  │ timeline, the │ │ sources and │ │ words,   │ │ state, risk, │ │ scope,  │
  │ honest no     │ │ dates       │ │ never    │ │ the record   │ │ walking │
  │               │ │             │ │ sends    │ │              │ │ away    │
  └───────┬───────┘ └──────┬──────┘ └────┬─────┘ └──────┬───────┘ └─────────┘
          │                │             │              │
          └────────────────┴──────┬──────┴──────────────┘
                                  v
                        ┌──────────────────┐
                        │   05_verifier    │  tries to break it before a customer sees it
                        └──────────────────┘        CLEAR · SPLIT · FLAG
```

Everything shared lives in `_shared/`: the handoff contract, the team roster, the house voice, and
the glossary.

---

## How a request actually flows

A real path, start to finish. Every card in this walkthrough exists in the repo, in the `examples.md`
of the folder that produced it, and all of them pass the gate.

1. **An inbound form arrives.** "40 person logistics company, drowning in manual scheduling."
   `00_orchestrator` reads it, names the case `fieldline-logistics`, picks an owner off the roster,
   and routes it. It does not answer the question. Routing is the whole job.

2. **`01_prospect_qualifier` runs a call.** Size, segment, budget, timeline, and the question that
   earns its place: *what would stop this from happening.* That one surfaces an incumbent contract
   expiring September 30, which never came up when they asked what the prospect wanted.

3. **`02_signal_research` builds a brief.** Finds a new VP of Operations who started in March, four
   months before that contract expires. Every claim carries a source and a date. Two sources disagree
   on headcount, so the brief reports the disagreement rather than picking one.

4. **`05_verifier` tries to break it.** Three independent lenses. Lens 2 catches that the buyer is
   listed as COO on one card and VP Operations everywhere checkable, which means the buyer seat is
   actually unidentified. One objection out of three, so **SPLIT**: proceed, but fix the record.

5. **`03_outreach_drafting` writes it**, in the owner's voice. The first attempt gets thrown away for
   failing the swap test: swap the company name in and it still reads fine, so it was never about
   this company. The rewrite is built on the thing that is actually specific, which is that our
   champion will have to justify a renewal to a boss who did not choose the incumbent.

6. **A human sends it.** Always. Nothing in this repo can send.

7. **`04_pipeline_coordinator` takes the case from there.** Deadlines, state, and a standing queue
   review that asks what is due, what is late, and what has quietly stopped moving.

---

## Two design decisions worth knowing about

**The verifier is its own folder.** Nobody can check their own work. The person who did the research
has already decided what the facts mean, and every later look confirms that reading rather than
testing it. So checking is a separate seat with a separate instruction: try to refute, not confirm.
It returns CLEAR, SPLIT, or FLAG, and **a FLAG never deletes anything.** It holds the item and hands
a human the reasons. An automated gate that silently drops work is unauditable, and the first time it
is wrong nobody will ever find out.

**Calibration is a first-class rule, not a nicety.** `05_verifier/rules.md` carries an explicit list
of things that are *not* objections: private equity ownership, subsidiary structure, an acquisition
in progress, unusual geography. A verifier that flags the merely unfamiliar gets overridden, and
after the third override people stop reading the flags. Then the gate is decorative while everyone
believes the work is checked, which is worse than having no gate at all.

---

## Setup

Ten minutes. Three files.

```bash
git clone https://github.com/kirksnider/back-office-os
cd back-office-os
cp _shared/roster.TEMPLATE.md      _shared/roster.md
cp _shared/house-voice.TEMPLATE.md _shared/house-voice.md
```

1. **`_shared/roster.md`** — who is on the team, what they own, how their writing sounds. Mark anyone
   still ramping; the system routes them work with the reasoning attached so the work doubles as
   training.
2. **`_shared/house-voice.md`** — your positioning, your proof point, your banned words. **This is the
   only file in the repo containing anything company-specific.** Everything else is generic on
   purpose, which is what makes the repo forkable.
3. **`01_prospect_qualifier/rules.md`** — the criteria table near the top. Size, segment, geography,
   budget, timeline. Replace the `[INPUT: ...]` markers.

Then grep for anything you missed:

```bash
grep -rn "\[INPUT:" .
```

Both filled-in files are gitignored, so your positioning never lands in a public fork by accident.

### Using it with Claude

Create a project and add the repo as project knowledge. Then start any request with:

> Read `00_orchestrator/identity.md` and `00_orchestrator/rules.md`. Route this request and produce a
> handoff card per `_shared/handoff-card.md`.

Follow the card to the next folder and read that folder's four files. Each specialist only needs its
own folder plus `_shared/`, which keeps context small enough that the rules actually get followed
rather than skimmed.

Run `py validate_handoff.py` on the cards it produces. Standard library only, Python 3, no install.

---

## Onboarding a new team member: day one

This is the bar the repo is built to: **hand it to someone new and have them useful by the end of the
day.** In order:

| Time | Read | Why |
|---|---|---|
| 15 min | This README | The shape of the thing |
| 20 min | `_shared/handoff-card.md` | The one format everything uses. If they only read one file, this |
| 15 min | `_shared/roster.md` and `glossary.md` | Who everyone is, what the words mean |
| 45 min | The `examples.md` of the two folders they will work in | **The fastest path in.** Real cards beat rules |
| 30 min | The `identity.md` and `rules.md` of those same folders | Now the rules have context |
| rest of day | Work a real case, running the gate on every card | |

The `examples.md` files are load-bearing, not decoration. Each one shows the specialist getting
something *wrong* first: a draft that fails its own swap test, a brief with an unresolved
contradiction, a batch stopped before sending. People learn a judgment call from watching it get
made, and they do not learn it from a bulleted list of principles.

---

## Repo map

```
back-office-os/
├── README.md
├── validate_handoff.py          the gate. run it
├── _shared/
│   ├── handoff-card.md          the contract. read this first
│   ├── roster.TEMPLATE.md       copy to roster.md, fill in
│   ├── house-voice.TEMPLATE.md  copy to house-voice.md, fill in
│   └── glossary.md
├── 00_orchestrator/             routes. never does the work
├── 01_prospect_qualifier/       fit, budget, timeline, the honest no
├── 02_signal_research/          facts, with sources and dates
├── 03_outreach_drafting/        the words. cannot send
├── 04_pipeline_coordinator/     deadlines, state, risk, the record
└── 05_verifier/                 tries to break it. CLEAR, SPLIT, FLAG
```

Every specialist folder holds the same four files: `identity.md` (who I am, what I do not own),
`rules.md` (always, never), `examples.md` (worked cases, including the wrong turns), and `handoff.md`
(what I need, what I produce, where it goes).

---

## Notes

**All examples are invented.** Every company, person, and situation in this repo is fictional.
Fieldline Logistics, Arbor Health, Linden Retail and the rest do not exist.

**Origin.** The folder-per-specialist structure and the four-file convention come from the ICM
methodology. The handoff card owes a debt to prior work in the same tradition, specifically the ideas
of scoping confidence to information completeness rather than deal quality, requiring at least one
gap on every handoff, and capping a blocking question at exactly one. What is new here is the
enforcement layer: the machine-checkable header, the validator, the verifier as a separate seat, and
the hold-versus-closed state distinction.

**License.** MIT. See `LICENSE`.
