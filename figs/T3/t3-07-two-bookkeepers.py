"""T3, Chapter 7, fig:cgr-two-bookkeepers. Two ways to write the carbon of a plant into an account, and the account of oil beside them."""

from _t3 import BACK, GONE, GREY, page, says, tint, words
from _t3_07 import HELD, YOUNG, bag, cane

from chb.figlib import FULL, figure


@figure("t3-07-two-bookkeepers", size=(FULL, 3.0), kind="drawing",
        alt="A table for 1 kg of polyethylene, in kg of carbon dioxide. Bookkeeper A writes minus 3.14 when the plant grows and has "
            "minus 3.14 at the gate; plus 3.14 when the bag burns; the end is 0. Bookkeeper B writes nothing, has 0 at the gate and "
            "0 at the end. For oil both write nothing at the start, 0 at the gate, plus 3.14 for the flame, and 3.14 at the end.")
def views(c):
    page(c, FULL, 3.0)
    v = f"{HELD:.2f}"
    X = (6.1, 8.9, 11.7)
    rows = [("the plant grows", (f"$-{v}$", "writes nothing", "no plant")), ("sum at the gate", (f"$-{v}$", "$0$", "$0$")), ("the bag burns", (f"$+{v}$", "writes nothing", f"$+{v}$")), ("sum at the end", ("$0$", "$0$", f"$+{v}$"))]
    words(c, 7.5, 7.15, "from cane")
    words(c, X[2], 7.15, "from oil")
    c.segment((4.8, 6.85), (10.2, 6.85), width=0.6)
    c.segment((10.5, 6.85), (12.9, 6.85), width=0.6)
    for x, t in zip(X, ("bookkeeper A", "bookkeeper B", "A and B"), strict=True):
        words(c, x, 6.5, t, colour="mutedtext")
    for k, (name, cells) in enumerate(rows):
        y = 5.5 - 1.15 * k
        if k % 2:
            c.polygon([(0.4, y - 0.5), (13.0, y - 0.5), (13.0, y + 0.5), (0.4, y + 0.5)], fill=tint(GREY, 0.88), color=None, layer=BACK)
        words(c, 0.7, y, name, pos="right")
        for x, t in zip(X, cells, strict=True):
            words(c, x, y, t, colour=YOUNG if t.startswith("$-") else GONE if t.startswith("$+") else "ink")
    says(c, 13.0, 0.5, "computed in kg of CO₂ for 1 kg of polyethylene")
