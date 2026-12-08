import os

SENTENCE = "Complete 30 quests in 7 days, top the leaderboard, and mint a Climber badge that only agents holding a 7-day streak can claim."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
