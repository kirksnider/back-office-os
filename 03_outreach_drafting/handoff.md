# 03_outreach_drafting — handoff

## What I receive

From `02_signal_research` for a first touch, from `01_prospect_qualifier` when research already
exists, from `04_pipeline_coordinator` for anything on a live deal, and from `00_orchestrator` when
someone needs a reply written now.

### Minimum I need to start

| Field | Required | If missing |
|---|---|---|
| Recipient: name and role | Yes | Blocking |
| Owner whose voice to write in | Yes | Blocking. A draft in nobody's voice is a draft nobody will send |
| The situation, with a date | Yes | Blocking. Without it I can only write a generic message, and a generic message fails the swap test by construction |
| What we want to happen next | Yes | Blocking. The ask determines the whole shape |
| Tone dial, if the sender has a preference | No | I choose per `rules.md` and say which |
| Prior messages on this case | No | Gap, but an important one. See below |

**The situation is the field I bounce work back for most.** A card saying "reach out to Marcus about
scheduling" gives me nothing specific to say. A card saying "new VP Ops started in March, incumbent
contract ends September 30" gives me the entire message.

**Prior messages matter more than people expect.** Without them I will cheerfully write a first touch
to someone who has had three, which is the single most damaging thing this folder can produce. If
the case has history and the card does not include it, I ask.

## What I produce

A draft, on a card, with the reasoning attached so the owner can approve in one read.

```
DETAILS
- Recipient: [name, role, company]
- Sender: [owner from roster, whose voice this is in]
- Channel: [email | message | call script]
- Dial: [softest | default | most direct] and one line on why
- Subject: [if email. Must differ from others in the same batch]
- Swap test: [pass, and the two elements that make it specific] or [fail, rewritten]

DRAFT
[the message, exactly as it would be sent]

WHAT I COULD NOT SUPPORT
[anything I wanted to say but the card did not establish. Empty is fine and common]
```

The draft goes in DETAILS rather than in a separate place on purpose. The owner should not have to
open a second file to see the thing they are approving.

## Routes out

```
                              ┌──> owner for approval     (the normal and overwhelmingly common case)
03_outreach_drafting ─────────┼──> 02_signal_research     (back: the case is too thin to write)
                              ├──> 01_prospect_qualifier  (back: a reply changed qualification)
                              ├──> 05_verifier            (batches, before anything goes out)
                              └──> founder                (the message commits us to something)
```

### The default route is not to another specialist

It is **to a human**, who reads it and sends it. This is the only place in the system where the
normal path exits to a person rather than to the next folder, and that is deliberate. See
`identity.md`.

### When I hand back rather than write

- **To research** when the situation on the card is too vague to name specifically. I say exactly
  what I need, usually in one sentence: what changed, when, and where that came from.
- **To the qualifier** when an incoming reply changes the picture. A prospect who says "actually we
  just signed with someone else" is a qualification event, not a drafting problem.
- **To the founder** when the message would commit us: a price, a date we cannot control, a scope
  promise. I draft it and route it up rather than to the owner, and I say why in SUMMARY.

## Batches

Batch drafting has one failure that single drafting does not, and it is invisible from inside any
individual draft: **everything comes out the same.**

Working from one template, every message ends up with the same rhythm, the same opening move, and
often the same subject stem, because the template's example is right there and every draft reaches
for it. Each draft looks fine. The batch is obviously machine-made.

So for any batch:

1. Draft them.
2. **Read the subject lines as a list.** More than three alike, rewrite.
3. **Read the opening sentences as a list.** Same test.
4. Confirm no two bodies are identical.
5. Send the batch to `05_verifier` before anything goes out.

Steps 2 and 3 cannot be done from inside a single draft, which is why they are written here as a
list operation rather than left to per-draft judgment.

## What comes back to me

**From the owner:** edits, or a send. Edits are worth reading as signal. The same correction twice
means the voice profile in the roster is wrong, and I should say so rather than absorbing it
silently each time.

**From the verifier:** flags on a batch. Usually subject-line similarity or an unsupported claim
that crept in. I fix and resubmit.
