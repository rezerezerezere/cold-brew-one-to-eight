"""Cold brew concentrate, one to eight: grams first, bitterness never."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 180


def run() -> None:
    recipe = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert recipe and "\n" not in recipe
    assert len(recipe) <= MAX_CHARS, f"recipe over {MAX_CHARS} chars"
    for needed in ("100g", "800g", "1:8", "coarse", "16h", "1:1", "salt"):
        assert needed in recipe, f"recipe missing {needed}"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(recipe + "\n", encoding="utf-8")
    print(recipe)


if __name__ == "__main__":
    run()
