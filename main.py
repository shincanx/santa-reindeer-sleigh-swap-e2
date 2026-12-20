"""Santa Pulls, Reindeer Naps - wordless Christmas Eve gag.

The reindeer is fast asleep in the sleigh seat under a blanket, one
harness strap still half on, while Santa wears the harness himself
and pulls. Copies the bundled entry.png to the output directory.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", here))
    out_dir.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("entry.png is not a PNG file")
    shutil.copyfile(source, out_dir / "entry.png")


if __name__ == "__main__":
    main()
