"""Funniest three-word production outage alert: writes /output/entry.txt."""
import os

# Exactly three words before the parenthetical reason.
LINE = "Users Found Prod (they clicked the one button QA swore nobody would touch)"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split("(", 1)[0].split()) == 3
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
