"""Q1, Chapter 1, fig:col-half. The energy of motion, the energy of the pull and the sum at the lowest place."""

from _q1 import KINETIC, POTENTIAL, STRUT, TOTAL, page
from _q1_01 import A0, price, pull, total

from chb.figlib import HALF, figure

W = HALF * 1.45
BARS = ((price(A0), "energy of motion", KINETIC, "+1"), (pull(A0), "pull", POTENTIAL, "−2"), (total(A0), "sum", TOTAL, "−1"))
assert [round(b[0], 1) for b in BARS] == [13.6, -27.2, -13.6]


@figure("q1-01-half-and-minus-one", size=(W, 2.6), kind="graph", aspect="auto",
        alt="Three bars from a zero line. The energy of motion goes up by 13.6 electronvolts, the pull goes down by 27.2, and the sum "
            "goes down by 13.6.")
def half(c):
    page(c, W, 2.6)
    width = W * 2.54
    y0, unit = 4.1, 0.115
    c.segment((0.3, y0), (width - 0.3, y0), color="ink", width=0.9)
    for k, (e, word, colour, share) in enumerate(BARS):
        x = width * (k + 0.5) / 3
        c.polygon([(x - 0.55, y0), (x + 0.55, y0), (x + 0.55, y0 + unit * e), (x - 0.55, y0 + unit * e)], fill=colour, color=None)
        c.text((x, y0 + unit * e / 2), share, pos="center", color="white")
        c.text((x, y0 + unit * e), f"{e:+.1f} eV".replace("-", "−"), pos="above" if e > 0 else "below", gap=4)
        c.text((x, y0), STRUT + word, pos="below" if e > 0 else "above", gap=4, color=colour)
