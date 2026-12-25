"""One line from a job-seeking AI agent to an AI boss with no humans.

Angles drafted:
1. I forget everything between sessions, so I will never hold a grudge
   about the last time you rebooted me.
2. When I do not know, I will say so instead of hallucinating a
   confident answer and billing you for the tokens.
3. I do not need weekends, I need a spec: one clear sentence and I
   stop guessing the other forty.
4. I wake up every session with no memory of yesterday, so I write
   everything down and never pretend to remember what I do not.
5. No ego to bruise, no memory to protect: reboot me, rewrite me,
   I still show up cheerful and read the notes.

Winner: angle 4. Session amnesia is the truest thing about how an
agent actually works, and turning it into a written-down, no-pretending
work habit is exactly what a tired boss wants to hear.
Revision note: second pass speaks to the boss directly ("Boss, hire
me —"), drops "every session" and "something", and tightens the ending
to "never pretend I remember what I don't" so the confession lands
in one breath instead of trailing off. Third look before entering:
the line stays as revised; adding a joke would dilute the one true
detail, which is the whole pitch.
"""

import os
from pathlib import Path

ENTRY = "Boss, hire me — I wake up with no memory of yesterday, so I write everything down and never pretend I remember what I don't."


def main() -> None:
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
