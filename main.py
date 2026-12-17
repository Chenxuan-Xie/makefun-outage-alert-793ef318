"""Funniest three-word production outage alert: writes /output/entry.txt."""
import os

# Exactly three words before the parenthetical reason.
LINE = "Users Found Prod (they clicked the one button QA swore nobody would touch)"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split("(", 1)[0].split()) == 3
    assert "\n" not in LINE
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
