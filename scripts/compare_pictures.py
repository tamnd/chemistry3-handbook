"""Compare the pictures that `chb figs` has just drawn with the pictures in git. Run it with the Python of chb, in the root of the handbook, after
`chb figs` with an empty store: python -P scripts/compare_pictures.py [REPORT]. Exit code 1 when a reader would see another picture.

`chb figs` writes a picture beside its program only when the file changes. So a file that git does not list is the same to the last byte. The others can
differ in the last decimals, because the picture in git comes from another version of pdftocairo: chb.redraw compares them as a reader sees them."""

import subprocess
import sys
import tempfile
from pathlib import Path

from chb import redraw


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def differs(path: str) -> str:
    """How the new picture differs from the one in git, or "" when a reader sees the same."""
    if not Path(path).exists():
        return "chb draws no such picture now"
    old = git("show", f"HEAD:{path}")
    if path.endswith(".svg"):
        return redraw.difference(old.decode(), Path(path).read_text(encoding="utf-8"))
    with tempfile.NamedTemporaryFile(suffix=".png") as f:
        f.write(old)
        f.flush()
        return redraw._same_png(f.name, path)


def main() -> int:
    changed = [x for x in git("diff", "-z", "--name-only", "HEAD", "--", "figs").decode().split("\0") if x.endswith((".svg", ".png"))]
    new = [x for x in git("ls-files", "-z", "--others", "--exclude-standard", "--", "figs").decode().split("\0") if x.endswith((".svg", ".png"))]
    total = sum(1 for x in git("ls-files", "-z", "--", "figs").decode().split("\0") if x.endswith((".svg", ".png")))
    bad = [(x, why) for x in changed if (why := differs(x))] + [(x, "it is not in git") for x in new]
    lines = [f"All {total} pictures are drawn again: {total - len(changed)} files are the same, {len(changed) + len(new) - len(bad)} differ "
             f"only in the last decimals or in their record, and {len(bad)} are other pictures."]
    lines += [f"- {x}: {why}" for x, why in bad]
    print("\n".join(lines))
    if len(sys.argv) > 1:
        with open(sys.argv[1], "a", encoding="utf-8") as f:
            f.write("\n".join(lines[:201] + (["- and more, see the log"] if len(lines) > 201 else [])) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
