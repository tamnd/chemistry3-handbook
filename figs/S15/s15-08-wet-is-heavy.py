"""S15, Chapter 8, fig:yld-wet-is-heavy. The same powder on the scale, wet and dry."""

from _s15 import MARK, WATER, page, pocket_scale
from _s15_08 import drop, heap

from chb.figlib import FULL, figure

assert f"{1.12 - 0.87:.2f}" == "0.25"


@figure("s15-08-wet-is-heavy", size=(FULL, 1.65), kind="drawing",
        alt="Left a scale with a wet heap of powder, 1.12 g, just from the filter. An arrow with drops of water, 0.25 g of water leaves. Right the same heap, dry, on a scale that shows 0.87 g.")
def f(c):
    page(c, FULL, 1.65)
    for x, words, wet, name in ((2.5, "1.12 g", True, "just from the filter"), (11.0, "0.87 g", False, "dry")):
        y = pocket_scale(c, x, 0.8, words, 3.4)
        heap(c, x, y, 2.5, 1.1, wet=wet)
        c.text((x, 0.4), name)
    c.arrow((4.9, 1.7), (8.6, 1.7), color=MARK, width=1.5)
    c.text((6.75, 1.25), "0.25 g of water", color=WATER)
    for x, y in ((5.6, 2.4), (6.4, 2.75), (7.2, 2.45), (6.0, 3.1), (7.0, 3.35)):
        drop(c, x, y, 0.13)
    c.text((6.75, 0.8), "leaves into the air", color="mutedtext")
