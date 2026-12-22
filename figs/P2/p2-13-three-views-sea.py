"""P2, Chapter 13, fig:sea-three-views-sea. A shell in sea water: what you see, the ions at its surface, and the symbols."""

from _p2_13 import CARB, PLUS, shell, tumbler

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib.particles import Vessel

O = 0.78
SHAPES = {"HCO3-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O),
                    ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)],
          "CO3^2-": [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O)]}
ch.conserved({"CaCO3": 1}, {"Ca^2+": 1, "CO3^2-": 1})


@figure("p2-13-three-views-sea", size=(FULL, 2.45), panels=3, kind="three-views",
        alt="Three panels. What you see: a shell in a glass of sea water, and nothing moves. What the particles do: on the "
            "surface of the solid, rows of calcium and carbonate ions; above it, single calcium and carbonate ions in the "
            "water, one leaves and one comes. What the symbols say: CaCO3 to Ca2+ and CO3 2-, both ways.")
def three_views_sea(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    tumbler(see, 5, 0.4, w=6.4, h=8.4, level=0.78)
    shell(see, 5, 0.7, 2.6)

    def ion(x, y, plus):
        do.circle((x, y), 0.74 if plus else 0.92, n=40, color=PLUS if plus else CARB, width=0.7, fill="white" if plus else "#F6DFC8")
        do.label((x, y), ch.tex("Ca^2+") if plus else ch.tex("CO3^2-"), pos="center", size="tiny")

    for row in range(2):
        for k in range(5):
            if (row, k) != (1, 2):
                ion(1.3 + 1.85 * k, 1.05 + 1.6 * row, (k + row) % 2 == 0)
    for x, y, plus in ((1.4, 8.5, True), (3.6, 6.6, False), (6.6, 8.5, False), (8.6, 6.2, True)):
        ion(x, y, plus)
    do.arrow((4.8, 2.6), (4.1, 5.5), width=1.1)
    do.arrow((8.4, 5.35), (7.4, 3.7), width=1.1)

    symbols.label((5, 7.6), ch.tex("CaCO3") + r"\mathrm{(s)}", pos="center")
    symbols.label((5, 6.3), r"\rightleftharpoons", pos="center")
    symbols.label((5, 5.0), ch.terms({"Ca^2+": 1, "CO3^2-": 1}), pos="center")
    symbols.label((5, 2.6), r"\Omega = \frac{[\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]}{K_\mathrm{sp}}", pos="center")
