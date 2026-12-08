"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one line, a bold prediction for crypto and AI in 2027, for the
make.fun bounty of the same name. Everything is judged on that line
alone, so it commits to a concrete outcome instead of a safe consensus
take: a named event, a named date, and a named winner. The twist is
that the value accrues to the agent doing the work, not to any coin
being traded — the prediction is about who gets paid, not what moons.
"""

import os

LINE = (
    "By December 2027, an AI agent will close its first $1M on-chain deal "
    "start to finish \u2014 and the winning crypto bet won't be a coin, "
    "it'll be the agent's own fee wallet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
