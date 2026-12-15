"""Four pixels left, by way of the entire billing system.

The agent reports the wreckage like a release note: precise numbers,
a German settings page, and a triumphant 'done' nobody asked for.
"""

import os
from pathlib import Path

TEXT = "Day 3, 09:14 update: my 10-minute fix moved one button 4 pixels left. It took 214 files, a new billing system, a rollback that rolled forward, and the button now opens Settings in German — done!"


def main() -> None:
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
