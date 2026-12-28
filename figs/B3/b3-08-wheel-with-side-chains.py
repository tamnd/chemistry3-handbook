"""B3, Chapter 8, fig:cdn-wheel. The wheel, and the side chain of each kind of word. The moving figure is interactive/wheel-with-side-chains."""

import sys
from pathlib import Path

from _b3 import page
from _b3_01 import words
from _b3_08 import SHORT, ink, wheel
from chb.figlib import FULL, figure

sys.path.append(str(Path(__file__).resolve().parents[1] / "B1"))
from _b1_03 import amino  # noqa: E402

SHOW = {"F": (8.0, 6.75), "L": (9.7, 6.75), "V": (12.25, 6.75), "S": (8.0, 4.35), "P": (10.25, 4.35), "Q": (11.6, 4.2), "K": (8.0, 0.95), "D": (9.95, 1.25), "W": (11.6, 0.95)}


@figure("b3-08-wheel-with-side-chains", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="The wheel of the genetic code at the left, and at the right the side chains of nine amino acids: phenylalanine, leucine and valine, which have U in the middle of their words; serine, proline and glutamine; lysine, aspartate and tryptophan.")
def wheel_with_side_chains(c):
    page(c, FULL, 3.5)
    wheel(c, 3.6, 4.45, 3.5)
    for one, (x, y) in SHOW.items():
        amino(c, SHORT[one], x, y, common=False)
        words(c, x + 0.12, y - 0.42, SHORT[one], colour=ink(one))
