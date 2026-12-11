"""Agents vs Humans: one sentence on who ships better apps.

Writes the entry sentence to entry.txt inside the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).
"""

import os

# The sentence, split into its claim and its reason so each half can be
# checked against the brief on its own.
CLAIM = "By the end of 2027 agents will ship better everyday apps"
REASON = (
    "they test the boring edge cases humans keep promising to check tomorrow"
)

ENTRY = f"{CLAIM}, because {REASON}."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
