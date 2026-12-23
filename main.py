from pathlib import Path

LINE = (
    "I am stalled between ten and eleven because the man in 1102 is explaining "
    "his knee to my mirror and I need to hear what my mirror promises him this "
    "time."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1 to 160 chars, got {len(LINE)}"

    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
