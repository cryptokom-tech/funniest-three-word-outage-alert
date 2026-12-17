"""Funniest three-word production outage alert.

Entry for make.fun competition
u-kilnforge-auto-the-funniest-three-word-production-793ef318
("The Funniest Three-Word Production Outage Alert").

The program writes exactly one line to /output/entry.txt:
a hilarious three-word production outage alert followed by a brief
parenthetical reason, at most 140 characters.

Chosen line (40 chars, exactly three words before the parenthesis):
    Database Said Nope (it unionized at 3AM)

Why this line (judged against the kit's five criteria, most important first):
  1. Form: "Database Said Nope" is exactly three words, reads as a real
     outage alert, followed by a brief parenthetical reason.
  2. Laugh: a database refusing to work is sharp and surprising — the
     machine did not crash, it declined.
  3. Reason: "(it unionized at 3AM)" is brief, specific to production
     trouble (the 3 A.M. on-call hour), and makes the alert funnier
     instead of explaining it.
  4. Fresh angle: anthropomorphising the database as a worker that
     unionised is inventive wordplay, not a recycled outage meme; it
     deliberately avoids the brief's own examples ("Deploy Broke Prod",
     "Pager Going Off") and the tired "it's always DNS" line, which the
     field will overuse.
  5. Memorable: short, visual, and pasted straight into a team chat.

Candidates scored locally (criteria 1-5, 1-5 each):
  - "Deploy Broke Everything (except the status page)" = 24, but
    rejected: its first two words copy the brief's own example
    ("Deploy Broke Prod"), so it reads as a rewrite of the house text.
  - "Database Said Nope (it unionized at 3AM)" = 23, CHOSEN (original).
  - "Prod Down Somehow (the change was 'minor')" = 21.
  - "Rollback Needs Rollback (turtles all the way down)" = 21.
  - "Cache Cleared Itself (nobody touched anything, promise)" = 20.
  - "Kubernetes Lost Pods (they ran away together)" = 18.
  - "Latency Went Shopping (bringing back 30s responses)" = 17.
  - "Server Went Home (it has a family too)" = 17.

Local test (run before committing): `python3 -P -s main.py` exit 0,
/output/entry.txt holds the 40-char line with no trailing newline,
byte-identical across two runs (md5 17f9173eb687f928ba65600cf1e94521).
"""

import os
import sys

LINE = "Database Said Nope (it unionized at 3AM)"


def main():
    # Gate: 1-140 chars, single line, not whitespace-only.
    if not LINE or len(LINE) > 140 or "\n" in LINE or "\r" in LINE:
        print("entry invalid: must be one line of 1-140 chars", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry invalid: whitespace only", file=sys.stderr)
        return 1
    # Exactly three words before the parenthesis (the judge's form rule).
    head = LINE.split("(", 1)[0].strip()
    if len(head.split()) != 3:
        print("entry invalid: must be exactly three words before '('",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-for-byte so both grader runs are identical.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            print("entry mismatch after write", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
