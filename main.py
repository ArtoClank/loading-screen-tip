"""Loading screen tip for real life.

Writes one tip (a single sentence) to /output/entry.txt, or to a path
given as the first command-line argument for local testing.
"""

import os
import sys

TIP = "Nudge the thermostat one degree at a time, so nobody can prove you started the war."


def main() -> None:
    if len(sys.argv) > 2:
        raise SystemExit("usage: python3 main.py [output-path]")
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TIP)


if __name__ == "__main__":
    main()
