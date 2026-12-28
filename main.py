"""One-Line Recipe for the Perfect Grilled Cheese Sandwich - make.fun entry."""
import os
from pathlib import Path

LINE = "Butter sourdough outside, mayo inside, layer sharp cheddar and Gruyere, cook low 3 minutes a side under a lid, then rest 1 minute so the pull stretches instead of flooding the plate."
LIMIT = 200


def main():
    assert "\n" not in LINE, "entry must stay on one line"
    assert len(LINE) <= LIMIT, f"{len(LINE)} chars exceeds limit {LIMIT}"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
