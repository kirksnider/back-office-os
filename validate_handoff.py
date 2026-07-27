#!/usr/bin/env python3
"""
The handoff gate.

Parses every handoff card it is given and exits non-zero if any of them is malformed.

    py validate_handoff.py                     # every card in the repo
    py validate_handoff.py 02_signal_research  # one folder
    py validate_handoff.py path/to/card.md     # one file

Why this exists
---------------
A handoff protocol written in prose is a suggestion. Every multi-agent system starts with good
intentions about what one specialist owes the next, and every one of them drifts, because nothing
notices when a card goes out thin. This script notices. It is the difference between a documented
rule and an enforced one.

It checks structure, not judgment. It cannot tell you a SUMMARY is vague. It can tell you the card
has no gaps listed, claims a source with no date, or is on hold with no wake date, which is most of
what actually goes wrong.

Standard library only. No install step.
"""

import os
import re
import sys
import datetime

HERE = os.path.dirname(os.path.abspath(__file__))

CARD_OPEN = "--- HANDOFF ---"
CARD_CLOSE = "--- END ---"
SKIP_DIRECTIVE = "validator: skip"

REQUIRED_KEYS = ["from", "to", "case", "owner", "date", "confidence", "state"]
REQUIRED_SECTIONS = ["SUMMARY", "DETAILS", "CONTEXT", "EVIDENCE", "GAPS", "NEXT ACTION"]

CONFIDENCE = {"high", "medium", "low"}
STATE = {"active", "hold", "closed"}

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
YEAR_RE = re.compile(r"(?:19|20)\d{2}")
BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
HRULE_RE = re.compile(r"^-{3,}$")
HEADING_RE = re.compile(r"^#{1,6}\s")
PLACEHOLDER_RE = re.compile(r"\[(?:INPUT|name from|TBD)", re.IGNORECASE)


def specialist_folders(root):
    """Folder names a card may route between, read from disk so the gate cannot drift from reality."""
    out = set()
    for name in os.listdir(root):
        if re.match(r"^\d\d_", name) and os.path.isdir(os.path.join(root, name)):
            out.add(name)
    return out


def find_cards(text):
    """Yield (start_line, body) for each card, skipping any marked as a teaching counter-example."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip() == CARD_OPEN:
            # look back a few lines for a skip directive
            window = "\n".join(lines[max(0, i - 3):i])
            close = None
            for j in range(i + 1, len(lines)):
                if lines[j].strip() == CARD_CLOSE:
                    close = j
                    break
            if close is None:
                yield i + 1, None  # unterminated
                return
            # A card runs from its header until the next card, a horizontal rule, or a markdown
            # heading. Without a terminator the final section absorbs whatever prose follows the
            # card in the document, which shows up as a phantom "NEXT ACTION lists 5 actions".
            end = len(lines)
            for j in range(close + 1, len(lines)):
                s = lines[j].strip()
                if s == CARD_OPEN or HRULE_RE.match(s) or HEADING_RE.match(s):
                    end = j
                    break
            if SKIP_DIRECTIVE not in window:
                yield i + 1, "\n".join(lines[i:end])
            i = end
        else:
            i += 1


def parse_header(body):
    header, rest = {}, []
    inside = False
    for line in body.splitlines():
        s = line.strip()
        if s == CARD_OPEN:
            inside = True
            continue
        if s == CARD_CLOSE:
            inside = False
            continue
        if inside:
            if ":" in s:
                k, v = s.split(":", 1)
                header[k.strip().lower()] = v.strip()
        else:
            rest.append(line)
    return header, "\n".join(rest)


def parse_sections(text):
    sections, current = {}, None
    for line in text.splitlines():
        stripped = line.strip()
        if stripped in REQUIRED_SECTIONS:
            current = stripped
            sections[current] = []
        elif current:
            sections[current].append(line)
    return {k: "\n".join(v).strip() for k, v in sections.items()}


def content_lines(block):
    return [ln for ln in block.splitlines() if ln.strip()]


def join_wrapped(lines):
    """Fold continuation lines into the bullet above them.

    People wrap long lines. Without this the second half of a wrapped claim looks like a whole
    claim with no date attached, and the gate reports a defect that is not there. A gate that
    cries wolf gets switched off, which is worse than not having one.
    """
    entries = []
    for ln in lines:
        if BULLET_RE.match(ln) or not entries:
            entries.append(ln.strip())
        else:
            entries[-1] += " " + ln.strip()
    return entries


def check_card(path, line_no, body, folders, today):
    """Return a list of human-readable problems."""
    problems = []

    def bad(msg):
        problems.append("%s:%d  %s" % (path, line_no, msg))

    if body is None:
        bad("card opened with '%s' but never closed with '%s'" % (CARD_OPEN, CARD_CLOSE))
        return problems

    header, rest = parse_header(body)

    for key in REQUIRED_KEYS:
        if key not in header or not header[key]:
            bad("header is missing required field '%s'" % key)

    frm, to = header.get("from", ""), header.get("to", "")
    if frm and frm not in folders and frm != "external":
        bad("'from: %s' is not a specialist folder or 'external'" % frm)
    if to and to not in folders and to != "founder":
        bad("'to: %s' is not a specialist folder or 'founder'" % to)
    if frm and frm == to:
        bad("'from' and 'to' are both '%s'; a card must move somewhere" % frm)

    case = header.get("case", "")
    if case and not SLUG_RE.match(case):
        bad("case '%s' is not a lowercase slug (use letters, digits, hyphens)" % case)

    owner = header.get("owner", "")
    if owner and PLACEHOLDER_RE.search(owner):
        bad("owner '%s' is still a placeholder; name a person from _shared/roster.md" % owner)

    date = header.get("date", "")
    if date:
        if not DATE_RE.match(date):
            bad("date '%s' is not YYYY-MM-DD" % date)
        else:
            try:
                datetime.date(*[int(p) for p in date.split("-")])
            except ValueError:
                bad("date '%s' is not a real date" % date)

    conf = header.get("confidence", "").lower()
    if conf and conf not in CONFIDENCE:
        bad("confidence '%s' must be one of: %s" % (conf, ", ".join(sorted(CONFIDENCE))))

    state = header.get("state", "").lower()
    if state and state not in STATE:
        bad("state '%s' must be one of: %s" % (state, ", ".join(sorted(STATE))))

    if state == "hold":
        wake = header.get("wake_on", "")
        if not wake:
            bad("state is 'hold' but there is no 'wake_on:' date; a pause with no end is a leak")
        elif not DATE_RE.match(wake):
            bad("wake_on '%s' is not YYYY-MM-DD" % wake)
        else:
            try:
                w = datetime.date(*[int(p) for p in wake.split("-")])
                if w < today:
                    bad("hold expired on %s; reopen it or close it, do not leave it parked" % wake)
            except ValueError:
                bad("wake_on '%s' is not a real date" % wake)
    elif "wake_on" in header:
        bad("'wake_on' is set but state is '%s'; only a hold takes a wake date" % (state or "unset"))

    sections = parse_sections(rest)
    for name in REQUIRED_SECTIONS:
        if name not in sections:
            bad("missing required section: %s" % name)
        elif not sections[name].strip():
            bad("section %s is empty" % name)

    gaps = sections.get("GAPS", "")
    if gaps.strip() and not content_lines(gaps):
        bad("GAPS has no content; every card names at least one gap")
    if gaps.strip().lower() in {"none", "n/a", "na", "-"}:
        bad("GAPS says '%s'; a card with no gaps has been rubber-stamped, not thought about"
            % gaps.strip())

    nxt = sections.get("NEXT ACTION", "")
    if nxt.strip():
        bullets = [ln for ln in content_lines(nxt) if BULLET_RE.match(ln)]
        count = len(bullets) if bullets else (1 if content_lines(nxt) else 0)
        if count > 1:
            bad("NEXT ACTION lists %d actions; exactly one is allowed" % count)

    ev = sections.get("EVIDENCE", "")
    if ev.strip() and ev.strip().lower() not in {"none", "none, no external claims"}:
        for entry in join_wrapped(content_lines(ev)):
            if not YEAR_RE.search(entry):
                bad("EVIDENCE claim has no date: %s" % entry.strip()[:70])

    return problems


def collect(target):
    if os.path.isfile(target):
        return [target]
    out = []
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__"}]
        for f in sorted(files):
            if f.endswith(".md"):
                out.append(os.path.join(root, f))
    return sorted(out)


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else HERE
    if not os.path.exists(target):
        print("no such path: %s" % target)
        return 2

    folders = specialist_folders(HERE)
    if not folders:
        print("warning: no NN_specialist folders found next to this script")
    today = datetime.date.today()

    problems, cards, files_with_cards = [], 0, 0
    for path in collect(target):
        try:
            text = open(path, encoding="utf-8").read()
        except (IOError, UnicodeDecodeError):
            continue
        if CARD_OPEN not in text:
            continue
        found = 0
        rel = os.path.relpath(path, HERE)
        if rel.startswith(".."):
            rel = path
        for line_no, body in find_cards(text):
            found += 1
            cards += 1
            problems.extend(check_card(rel, line_no, body, folders, today))
        if found:
            files_with_cards += 1

    print("handoff gate: %d card(s) in %d file(s)" % (cards, files_with_cards))
    if problems:
        print("")
        for p in problems:
            print("  FAIL  %s" % p)
        print("\n%d problem(s). Fix them before passing this work on." % len(problems))
        return 1
    print("all cards well formed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
