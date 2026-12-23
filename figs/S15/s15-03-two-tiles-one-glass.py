"""S15, Chapter 3, fig:tbl-two-tiles-one-glass. Two tiles of the wall table and a glass of water on a scale show the same digits."""

from _s15 import MARK, page
from _s15_03 import molar, tile, tumbler, weigh, words

from chb.figlib import FULL, figure

assert f"{molar({'H': 2, 'O': 1}):.2f}" == "18.02"


@figure("s15-03-two-tiles-one-glass", size=(FULL, 2.0), kind="drawing",
        alt="On the left the tiles of hydrogen, 1.008, and oxygen, 16.00, with the sum 1.008 plus 1.008 plus 16.00 equals 18.02. On the right a small glass with a sip of water on a pocket scale that shows 18.0 g.")
def f(c):
    page(c, FULL, 2.0)
    tile(c, 1.0, 2.0, "H")
    tile(c, 3.4, 2.0, "O")
    c.text((3.05, 4.65), "from the wall", color=MARK)
    c.label((3.05, 1.2), r"1.008 + 1.008 + 16.00 =", pos="center")
    c.label((3.05, 0.5), r"\mathbf{18.02}", pos="center", size="large")
    top = weigh(c, 10.6, 0.45, "18.0 g", w=3.0)
    tumbler(c, 10.6, top, 1.9, 2.5, 0.24)
    c.text((10.6, 4.65), "from the kitchen", color=MARK)
    words(c, 12.0, 2.05, ["18 mL", "of water"], pos="right")
    c.arrow((6.3, 1.2), (8.6, 1.2), color=MARK, width=1.1)
    c.arrow((8.6, 1.2), (6.3, 1.2), color=MARK, width=1.1)
    c.text((7.45, 1.35), "why the same?", pos="above", color=MARK)
