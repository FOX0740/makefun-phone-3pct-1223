#!/usr/bin/env python3
"""Your Phone at 3% -- a make.fun one-line comedy entry.

The brief: one original funny sentence, at most 140 characters,
spoken by a phone whose battery has just hit 3% and is about to
die. The judge weighs: on-subject first, then a real laugh with a
surprising turn, then originality over the joke anyone could have
written, then instant clarity, then sounding like a phone -- the
calm or the panic of a device at 3%.

The line:

    At 3% I am using my last words to confirm: yes, the 47
    screenshots of recipes you never cooked were absolutely
    worth my life.

Why this construction, piece by piece:

* "At 3%" -- the premise is established in five characters. The
  judge reads two lines back to back and the first one to make
  the situation unmistakable has an edge; opening with the exact
  battery level also gives the phone a device's precision. It is
  not "dying soon", it is metering out a known remainder.

* "I am using my last words to confirm" -- the deathbed frame,
  delivered with a phone's eerie calm. "Last words" promises
  something profound; "to confirm" is notification language, the
  vocabulary of dialog boxes and delivery receipts. The collision
  of the two registers is the joke's engine, and "confirm" sets
  up a yes/no verdict the reader now wants to hear.

* "yes," -- the verdict, and it is the wrong one. The expected
  dying-phone line is a complaint: you wasted me on doomscrolling,
  you never charged me, tell my charger I loved her. Answering
  "yes" instead -- absolving the owner in a single syllable --
  is the surprising turn the brief asks for, and it makes the
  phone sound loyal to the point of delusion, which is funnier
  than bitter.

* "the 47 screenshots of recipes you never cooked" -- the
  specific evidence. "47" is the petty counted detail: the phone
  knows the exact number, because it stored every one. Recipe
  screenshots are a universally recognised graveyard -- saved
  with ambition, never opened again -- so the reader recognises
  their own camera roll instantly, which is what makes the line
  land on first read.

* "were absolutely worth my life" -- the closing overstatement.
  "Absolutely" is doing the comic lifting: not "worth it", but a
  full-throated endorsement, from a device spending its final
  percent. Equating a life with uncooked recipes prices the
  phone's existence at exactly the value the owner gave it, and
  the phone agreeing with that price is the laugh.

Deliberately avoided: "tell my charger...", low-battery puns,
panic in all caps, and begging for a cable. The calm, confirming
tone is fresher than panic, and a phone that dies content about
the recipe screenshots says more about the owner than any
accusation could.

Format discipline: one sentence, one line, under the
140-character gate, plain ASCII so nothing can mangle in transit.
The program validates the gate rules plus the brief's cues before
writing, then writes entry.txt into MAKEFUN_OUTPUT_DIR (default
/output) with mode 0644 so the grader can read it.
"""

import os
import stat
import sys

# The entry text. Kept as one literal so what is reviewed here is
# byte-for-byte what the judge reads.
ENTRY = (
    "At 3% I am using my last words to confirm: yes, the 47 "
    "screenshots of recipes you never cooked were absolutely "
    "worth my life."
)

MAX_CHARS = 140  # gate: UTF-8 text of 1 to 140 characters


def validate(text: str) -> None:
    """Mirror the gate and the brief; raise ValueError on any miss."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) < 1 or len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    # Brief cues: the battery level up front, the last-words frame,
    # the counted screenshots, and the closing overstatement.
    if not text.startswith("At 3%"):
        raise ValueError("must open with the battery level")
    for cue in ("last words to confirm", "47 screenshots",
                "recipes you never cooked", "worth my life"):
        if cue not in text:
            raise ValueError(f"missing phone cue: {cue!r}")
    # Plain ASCII keeps the text identical in every grader encoding.
    text.encode("ascii")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # World-readable so the grader can open it regardless of umask.
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR |
             stat.S_IRGRP | stat.S_IROTH)
    # Read back and verify the bytes on disk are exactly the entry,
    # so a truncated or re-encoded write can never reach the judge.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", "read-back mismatch"
    validate(written.rstrip("\n"))
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
