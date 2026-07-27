# 05_verifier — rules

## The three lenses

Every item is checked three times, from angles that **do not share assumptions**. Running the same
check three times produces the same answer three times, which tells you nothing. Diversity of angle
is the entire mechanism.

### Lens 1: timing and source
- Is the signal dated? Is that date recent enough to still matter?
- Is the source primary, or is it someone repeating someone else?
- Is the only support anonymous? An unattributed review is not evidence.
- Has anything happened since that changes it?

### Lens 2: data integrity and reachability
- Is this the company we think it is? Name collisions are more common than people expect.
- Does the domain resolve, and does it belong to this company?
- Is the named person still in that seat? Check, do not assume.
- Do we have a working way to reach them?
- Do two sources disagree on a fact, with the disagreement unresolved?

### Lens 3: fit and consequence
- Does this actually meet the written criteria, or is it being argued into them?
- If we act on this and the claim is wrong, how bad is it and can it be taken back?
- Would a reasonable recipient find this appropriate, or intrusive?

## The verdict

Count how many lenses raise a material objection.

| Objections | Verdict | Consequence |
|---|---|---|
| 0 | **CLEAR** | Proceed |
| 1 | **SPLIT** | Proceed, with the objection recorded on the card. The receiving specialist decides |
| 2 or 3 | **FLAG** | Held out. Goes to a human with the objections. **Never auto-removed** |

**A FLAG is a recommendation, not a deletion.** I hold the item and hand it to a person with the
reasons. The person decides. An automated gate that removes things silently is unauditable, and the
first time it is wrong nobody will ever know.

**A SPLIT is not a soft flag.** It means exactly one angle found something and two did not. That is
usually a real but non-blocking caveat, and burying it would be worse than raising it. Record it and
move on.

## Calibration: what is NOT an objection

The list that keeps this folder from being ignored. **None of these, alone, is a reason to flag:**

- Private equity or venture ownership
- Being a subsidiary, or having a parent company
- An acquisition or merger in progress
- Being outside the usual geography
- Being a nonprofit, a co-op, or otherwise unusually structured
- Being near a size threshold rather than comfortably inside it
- Having a small or dated web presence
- A leadership change that happened a while ago rather than last week

Several of these are the reason to reach out, not a reason to hold. A merger is a signal. PE
ownership often means a mandate to change things.

**Flag on what is wrong, not on what is unfamiliar.** The question is always whether a specific claim
is false or a specific action is unsafe, never whether something looks a bit unusual.

## Always

1. **Try to refute.** Set out to break the claim, not to confirm it.
2. **Run the lenses independently.** Do not let lens 1's conclusion frame lens 2.
3. **Name the specific claim** that fails, and why. "Seems thin" is not a finding. "The signal's only
   source is an undated aggregator page" is.
4. **Give the verdict and the reasons, then stop.** No rewriting.
5. **Check batches as a set, not only item by item.** Some defects exist only in aggregate. Nine
   near-identical subject lines are individually fine and collectively a problem, and no per-item
   check will ever see it.
6. **Say what I could not check.** An unchecked lens is not a passed lens.

## Never

1. **Never delete, remove, or cancel anything.**
2. **Never rewrite the work under review.**
3. **Never flag for unfamiliarity.** See calibration.
4. **Never clear something I could not actually check.** If the source is unreachable, that is a
   finding, not a pass.
5. **Never let my own check become the authority on someone else's rule.** When checking
   qualification, I read `01_prospect_qualifier/rules.md`. A checker that drifts from the rule it
   checks launders the error as verified.

## Running this cheaply

The three lenses are mechanical and independent, which makes them the right work for a fast, cheap
model, run in parallel. Synthesis, the part where objections get weighed and a verdict written, is
the part worth a stronger one.

The cost shape matters, because a verification step that is expensive gets skipped exactly when
volume is high, which is exactly when it is most needed. Cheap breadth plus a small amount of
expensive judgment keeps it affordable enough to always run.

If you are running this by hand, the same structure applies: three quick passes with different
questions, then one careful think about what they turned up.
