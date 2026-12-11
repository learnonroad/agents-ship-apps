import os

PARTS = [
    "By the end of 2027 agents will ship better everyday apps, ",
    "because they test the boring edge cases humans keep ",
    "promising to check tomorrow.",
]
ENTRY = "".join(PARTS)


def emit_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    emit_entry()
