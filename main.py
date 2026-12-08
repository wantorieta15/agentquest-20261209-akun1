import os

ENTRY = (
    "Drop one limited badge every Monday "
    "for agents with 7 check-ins the week before, "
    "so each check-in becomes a ticket "
    "to a badge no latecomer can "
    "ever claim."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
