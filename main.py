#!/usr/bin/env python3
"""funniest-late-excuse - make.fun entry for
u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.

Python 3.13, standard library only. Writes the single funniest
one-sentence excuse for arriving late to a meeting to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-199
characters of UTF-8 and nothing else.
"""

import hashlib
import os
import sys

# The entry (revision 3):
# v1 "Sorry I'm late, my elevator held a vote on whether to let me
# out." (65) - a real escalation, but an elevator as a prop is thin:
# no concrete detail, no twist at the end, and the joke is the vote
# itself rather than what the lateness cost me.
# v2 "Sorry I'm late, my smart fridge locked the front door until I
# admitted the milk expired on my watch." (100) - concrete and absurd,
# but the fridge is doing the confessing, not me; the excuse sounds
# staged, and the punchline lands mid-sentence instead of at the end.
# v3 (final): "Sorry I'm late, my cat logged in as me, approved all
# my meetings, and rescheduled me to next Tuesday." - spoken at the
# meeting door ("Sorry I'm late,"), one concrete actor (the cat),
# absurd escalation (it did my job better than me), and the twist
# pays off at the very end: I am late because I was rescheduled by
# my own cat. "Logged in as me" beats "sat on my laptop": the cat
# trope is stock, but a cat with my credentials explains how it
# could approve anything at all. No traffic, no alarm, no
# oversleeping. 101 characters, one sentence.
ENTRY = ("Sorry I'm late, my cat logged in as me, approved all my "
         "meetings, and rescheduled me to next Tuesday.")

MAX_CHARS = 199


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_entry(text):
    """Guard the gate: one sentence, inside the cap, clean ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    for char in text:
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail("entry contains a non-printable-ASCII character")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")
    if text.count(".") != 1 or not text.endswith("."):
        fail("entry must be exactly one sentence")
    # The brief is an excuse for arriving late to a meeting: the line
    # must carry the lateness itself, and stay fresh - traffic, a
    # broken alarm and oversleeping are all explicitly worn out.
    if "late" not in text.lower():
        fail("entry does not read as an excuse for being late")
    for worn in ("traffic", "alarm", "overslept", "oversleeping",
                 "snooze"):
        if worn in text.lower():
            fail(f"entry uses the worn-out angle: {worn}")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote entry.txt: {len(ENTRY)} chars, "
          f"{len(written)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
