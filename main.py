"""Write the Wi-Fi router's one-line excuse to the output directory."""

import os
from pathlib import Path

LINE = (
    "I dropped for thirty seconds to see who'd notice; every phone "
    "in the house did, instantly, screaming at my blinking red light."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
