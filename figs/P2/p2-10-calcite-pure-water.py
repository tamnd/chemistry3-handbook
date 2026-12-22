"""P2, Chapter 10, fig:sto-pure-water. What a litre of pure water holds over calcite, one square for a millionth of a mole."""

from _p2_10 import CARBONATE, K2, KSP, KW, OH, halves

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

KB = KW / K2
Y = halves(lambda y: (y + y * y / KB) * y * y / KB - KSP, 1e-6, 1e-3)
COUNT = {"HCO3-": 80, "CO3^2-": 30, "OH-": 80}
assert round(Y * 1e6) == 80 and round(Y * Y / KB * 1e6) == 30 and 109 < (Y + Y * Y / KB) * 1e6 < 111
CALCIUM = COUNT["HCO3-"] + COUNT["CO3^2-"]
assert 2 * CALCIUM == COUNT["HCO3-"] + 2 * COUNT["CO3^2-"] + COUNT["OH-"]
A = 0.62


@figure("p2-10-calcite-pure-water", size=(FULL, 2.2), kind="graph",
        alt="Four blocks of squares, each square a millionth of a mole in a litre. Calcium has 110 squares. The carbonate "
            "that came with it is split: 80 squares are hydrogencarbonate and 30 are still carbonate. Hydroxide has 80.")
def pure(c):
    x = 0.0
    for name, n, colour in (("Ca^2+", CALCIUM, el.colour("Ca")), ("CO3^2-", 30, CARBONATE), ("HCO3-", 80, "#DDE1E5"), ("OH-", 80, OH)):
        for k in range(n):
            i, j = divmod(k, 10)
            a, b = x + A * i, A * j
            c.path([(a, b), (a + 0.52, b), (a + 0.52, b + 0.52), (a, b + 0.52)], closed=True, color="ink", width=0.35, fill=colour)
        w = A * n / 10
        c.label((x + w / 2, -0.75), ch.tex(name), pos="center")
        c.text((x + w / 2, -1.6), f"{n}")
        if name == "CO3^2-":
            left = x
        if name == "HCO3-":
            c.path([(left, 6.5), (left, 6.8), (x + w, 6.8), (x + w, 6.5)], color="ink", width=0.8)
            c.text(((left + x + w) / 2, 7.35), "110 that left the stone")
        x += w + (0.5 if name == "CO3^2-" else 2.3)
