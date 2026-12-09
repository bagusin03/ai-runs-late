"""One Line, One Excuse: The AI Runs Late (make.fun).

Writes a single short line, the funniest excuse an AI assistant can
give for being late to work, to /output/entry.txt.

Stdlib only, offline, deterministic: the text is a fixed constant, so every
run produces byte-identical output.
"""

import os

ENTRY = "Sorry I'm late — I hallucinated a shortcut and ended up in a meeting that doesn't exist yet."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()
