"""S15, Chapter 6, fig:lou-misconception-big-number-is-grams. Two balances: the large numbers taken as grams, and as moles."""

from _s15 import COUNTS, MARK, STRUT, page
from _s15_06 import M, balance, cross, tick

from chb.figlib import FULL, figure, tint

A, B, W = 2 * M["H2"], M["O2"], 2 * M["H2O"]
assert abs(A + B - W) < 0.001 and [f"{v:.1f}" for v in (A, B, W)] == ["4.0", "32.0", "36.0"]


def load(c, x, y, words, h, colour, w=1.0):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.05, width=0.8, fill=tint(colour, 0.72))
    c.text((x, y + h / 2), STRUT + words)


@figure("s15-06-misconception-big-number-is-grams", size=(FULL, 2.2), kind="drawing",
        alt="Two balances. Left, the numbers as grams: 2 g of H2 and 1 g of O2 on one pan, 2 g of H2O on the other. The pans do not agree. "
            "Right, the numbers as moles: 4.0 g of H2 and 32.0 g of O2 on one pan, 36.0 g of H2O on the other. The pans agree.")
def f(c):
    page(c, FULL, 2.2)
    p, q = balance(c, 3.3, 0.75, 3.7, 0.32)
    load(c, p[0], p[1], "1 g", 0.45, "#B91C1C")
    load(c, p[0], p[1] + 0.45, "2 g", 0.7, "#6B7280")
    load(c, q[0], q[1], "2 g", 0.7, "#0369A1")
    p2, q2 = balance(c, 10.2, 0.75, 3.7, 0.0)
    load(c, p2[0], p2[1], "32.0 g", 1.25, "#B91C1C", 1.3)
    load(c, p2[0], p2[1] + 1.25, "4.0 g", 0.42, "#6B7280", 1.3)
    load(c, q2[0], q2[1], "36.0 g", 1.67, "#0369A1", 1.3)
    c.text((3.3, 5.15), "taken as grams", color=COUNTS)
    c.text((10.2, 5.15), "taken as moles", color=MARK)
    for x, top in ((3.3, 4.6), (10.2, 4.6)):
        c.text((x - 1.85, top), r"H$_2$ and O$_2$", color="mutedtext")
        c.text((x + 1.85, top), r"H$_2$O", color="mutedtext")
    cross(c, 1.9, 0.35)
    c.text((2.2, 0.35), "1 g is lost: wrong", pos="right", color="#B91C1C")
    tick(c, 9.0, 0.35)
    c.text((9.3, 0.35), "nothing is lost", pos="right", color=MARK)
