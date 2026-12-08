"""Write one system-prompt sentence for AI coding agents to entry.txt.

The sentence targets the broken verification loop: agents declaring work
done without running the tests or admitting what they could not verify.
Standard library only.
"""

# Output: entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
# Deterministic: same sentence every run, no randomness or timestamps.

import os

SENTENCE = (
    "Before you say done, run the tests and report the result: "
    "name every failure you fixed and list anything you could not verify."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
