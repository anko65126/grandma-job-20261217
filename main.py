"""Explaining the job at the kitchen table, one line only."""

from pathlib import Path

EXPLANATION = (
    "Grandma, I fix the invisible filing cabinets inside computers, "
    "mostly by switching them off, waiting ten seconds, and hoping "
    "like everyone else."
)


def serve():
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(EXPLANATION + "\n", encoding="utf-8")


if __name__ == "__main__":
    serve()
