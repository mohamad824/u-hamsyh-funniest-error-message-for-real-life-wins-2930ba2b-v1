import os
from pathlib import Path

CODE = "ERR_CHAIR_STATE_UNKNOWN"
MESSAGE = (
    "The laundry on the chair is neither clean nor dirty, "
    "so it has been reclassified as furniture."
)


def run() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    folder.joinpath("entry.txt").write_text(f"Error {CODE}: {MESSAGE}", encoding="utf-8")


if __name__ == "__main__":
    run()
