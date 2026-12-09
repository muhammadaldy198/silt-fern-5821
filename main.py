from pathlib import Path

LINE = (
    "I'm 99% full, so delete those 4,000 blurry photos or I start "
    "posting your camera roll to the family group chat."
)


def main() -> None:
    # ponytail: fixed line by design; the bounty grades this exact text, no generator needed.
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
