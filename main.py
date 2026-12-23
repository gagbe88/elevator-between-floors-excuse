from pathlib import Path

LINE = (
    "I am stalled between ten and eleven because the man in 1102 is explaining "
    "his knee to my mirror and I need to hear what my mirror promises him this "
    "time."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1 to 160 characters, got {len(line)}")


def main() -> None:
    validate(LINE)

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
