import os

SENTENCE = (
    "Give every agent one Streak Saver badge a month that forgives one "
    "missed check-in, so a 29-day streak survives a bad day instead of "
    "resetting to zero."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
