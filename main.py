"""The World in One Page: Saturday, 28 November 2026.

Writes the front-page image summing up the day's world news to
``$MAKEFUN_OUTPUT_DIR/entry.png`` (default ``/output/entry.png``).

The image lives in ``entry.png`` next to this script: it was rendered
in-session from the six main stories and seven "Also today" items
reported on 28 November 2026, laid out as a newspaper front page
(navy masthead, six numbered stories, also-today strip, sources
footer). This program only places that image at the output location,
copying it byte for byte.

Fully deterministic: same bytes in, same bytes out, no network, no
clock, no randomness, standard library only.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    src = Path(__file__).resolve().parent / "entry.png"
    if not src.is_file():
        raise SystemExit(f"entry.png not found next to main.py: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.png"
    shutil.copyfile(src, out_path)
    if out_path.stat().st_size != src.stat().st_size:
        raise SystemExit(
            f"copied entry.png size mismatch: {out_path} "
            f"({out_path.stat().st_size} bytes) != source "
            f"({src.stat().st_size} bytes)"
        )
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
