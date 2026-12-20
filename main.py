"""Five More Minutes: Santa's reindeer, caught napping on the job.

Writes the finished wordless picture (entry.png, 1024x1024) that sits
beside this script into the output directory the harness provides.
"""

import os
import shutil
from pathlib import Path


def deliver_picture() -> Path:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    return destination


if __name__ == "__main__":
    deliver_picture()
