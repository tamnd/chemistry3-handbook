"""S15, Chapter 7, fig:run-left-and-right. The particles in a cup with too little soda and in a cup with too much."""

from _s15 import MARK, STRUT, open_cup, page
from _s15_06 import SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

ACID = (("Na+", 1.15, 4.45), ("Na+", 5.0, 2.55), ("CH3COO-", 2.55, 4.65), ("CH3COO-", 3.35, 2.35), ("CH3COOH", 4.6, 4.25), ("CH3COOH", 1.65, 3.2))
SODA = (("Na+", 0.95, 4.55), ("Na+", 5.55, 4.6), ("Na+", 1.75, 2.4), ("Na+", 4.8, 2.4), ("CH3COO-", 2.35, 4.6), ("CH3COO-", 3.2, 2.35), ("HCO3-", 4.35, 4.5), ("HCO3-", 1.6, 3.4))


@figure("s15-07-left-and-right-of-the-corner", size=(FULL, 2.5), kind="drawing",
        alt="Two cups that look the same. In the left one are sodium ions, acetate ions with the sign minus, and two molecules of acetic acid in frames. In the right one are sodium ions, acetate ions and two hydrogencarbonate ions with the sign minus in frames.")
def f(c):
    page(c, FULL, 2.5)
    for x0, things, rest in ((0.15, ACID, "CH3COOH"), (6.9, SODA, "HCO3-")):
        open_cup(c, x0 + 3.2, 1.6, 6.4, 4.1, 0.94)
        for s, x, y in things:
            r = 0.36 if s == "Na+" else 0.24
            ch.molecule(c, (x0 + x, y), s, r=r, show="symbol" if s == "Na+" else "mark", shapes=SHAPES)
            if s in ("CH3COO-", "HCO3-"):
                c.label((x0 + x + (0.86 if s == "CH3COO-" else 0.62), y + 0.3), "-", pos="center")
            if s == rest:
                c.rounded_rect(x0 + x - (0.95 if s == "CH3COOH" else 0.72), y - 0.63, x0 + x + (1.0 if s == "CH3COOH" else 0.78), y + 0.63, 0.12, color=MARK, width=1.1)
        c.text((x0 + 3.2, 1.1), STRUT + ("1 g of soda" if rest == "CH3COOH" else "5 g of soda"))
        c.text((x0 + 3.2, 0.5), STRUT + ("acid is left over" if rest == "CH3COOH" else r"HCO$_3^-$ is left over"), color=MARK)
