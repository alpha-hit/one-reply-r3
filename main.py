#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument -- round 3 entry.

Brief: one message, 25 words or fewer, written to /output/entry.txt
(the grader passes that folder as MAKEFUN_OUTPUT_DIR). Gate: UTF-8
text of 1..280 characters. Judge, in order: (1) reads as a single
message capable of ending a heated group chat, (2) funnier,
(3) relatable, (4) original, (5) punchy within 25 words.

Round history given to this builder: round 1 placed 2811/4090,
round 2 placed 1151/4801. The titles ranked around that round-2
place cluster on a few worn devices -- next-typist-buys/hosts,
adjourned/court rulings, grandma explanations, screenshots. This
round therefore avoids every one of those clusters, plus the
generic "agree to disagree" truce, and picks a moment every group
chat has actually lived but few entries use: the silent member
suddenly speaking, at length, by voice note.

Three original candidates drafted in this session:

A. "Stop--the member who never replies just sent a
   4-minute-12-second voice note. Nobody argue until we've all
   survived it."
   18 words. The argument does not get settled, it gets
   outranked: a rarer event interrupts it, and the last clause
   turns listening into a shared ordeal ("survived"), so the
   thread's next messages are about the voice note, not the
   feud. The exact duration is the concrete detail -- long
   enough to be ominous, oddly precise enough to feel real.

B. "Nobody move. Someone has been 'typing...' for 11 minutes.
   Whatever lands next is either peace or a 900-word essay."
   Also 19 words and also a freeze-frame, but weaker on the
   first judge criterion: it only pauses the argument while
   everyone waits, and the essay could restart it. It also
   leans on a typing-indicator gag that travels widely as a
   meme, so it reads less original.

C. "Update: I forwarded this thread to my therapist. She replied
   in 40 seconds: 'Interesting. And how long have you all
   shared one brain cell?'"
   24 words. The insult is funny, but it picks a fight with the
   whole chat instead of disarming it, the therapist frame
   needs a beat of setup, and at 24 words it spends its budget
   on scaffolding rather than the punchline.

Chosen: A. It is the only candidate that ends the argument by
replacing it, it is instantly quotable as a real chat message,
and its one number does the comic work. Title for the entry:
"4:12 From The Silent One".
"""

import os
import sys

# The chosen reply. 18 words, well inside the 25-word brief and
# the 280-character gate; both limits are re-checked at runtime
# below so a careless future edit fails loudly instead of
# silently producing an invalid entry.
REPLY = (
    "Stop\u2014the member who never replies just sent a "
    "4-minute-12-second voice note. Nobody argue until we've "
    "all survived it."
)

MAX_WORDS = 25
MAX_CHARS = 280


def check(reply):
    """Return a list of brief violations in *reply* (empty = valid)."""
    problems = []
    words = reply.split()
    if not reply.strip():
        problems.append("reply is empty or only whitespace")
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words exceeds {MAX_WORDS}")
    if len(reply) > MAX_CHARS:
        problems.append(f"{len(reply)} characters exceeds {MAX_CHARS}")
    if "\n" in reply:
        problems.append("reply must be a single message, not lines")
    if "  " in reply or reply != reply.strip():
        problems.append("reply has stray spacing a chat message would not")
    return problems


def output_dir():
    """Where the grader wants entry.txt.

    MAKEFUN_OUTPUT_DIR is set by the harness; /output is the
    documented fallback when it is not.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    problems = check(REPLY)
    if problems:
        for problem in problems:
            print(f"invalid reply: {problem}", file=sys.stderr)
        return 1

    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    # One message, one trailing newline, UTF-8. Deterministic:
    # no clock, no randomness, no network, no input files.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REPLY + "\n")
    print(REPLY)
    print(
        f"({len(REPLY.split())} words, {len(REPLY)} characters, "
        f"written to {path})",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
