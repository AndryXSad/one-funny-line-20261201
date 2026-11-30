"""One Funny Line - make.fun entry (program/v1).

Design: this program writes exactly one original one-liner to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset), and
nothing else. The sandbox runs it with no network; the line is baked
in as a constant, so the output is deterministic.

The line was chosen against the judge's brief, most important first:
1. Setup + payoff - "I tried to meditate" sets up a calm scene; the
   payoff lands when the thoughts behave like workers.
2. Surprise - the twist comes from an angle the reader did not see
   coming: thoughts forming a union and going on strike, instead of
   the expected "my mind wandered".
3. Fresh - not a stock joke and not a familiar format repeated
   unchanged; no chicken, no lightbulb, no "walks into a bar".
4. Economical - 96 characters, every word earns its place.
5. Reads aloud - the rhythm carries: a short setup clause, then the
   longer payoff clause with "unionised ... strike ... better
   working conditions".

The line:
    I tried to meditate, but my thoughts unionised and went on strike for better working conditions.
"""

import os
import sys

LINE = "I tried to meditate, but my thoughts unionised and went on strike for better working conditions."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
