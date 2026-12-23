"""S13, Chapter 6, fig:tea-misconception-wants-eight. The bill for the step from the sodium atom to the ion with a full shell."""

from _s13 import electron, page, shells
from _s13_06 import OUTER, PRICES, SHELLS, core

from chb.figlib import FULL, figure

ONE = PRICES["Na"][0]


@figure("s13-06-misconception-wants-eight", size=(FULL, 2.3), kind="drawing",
        alt="Left, a sodium atom with the shells 2, 8, 1. Right, the sodium ion with 2, 8 and one electron far away. Between them lies a bill: "
            "one electron, 5.139 electronvolts, to pay before it goes. Under it stands: a full shell pays nothing.")
def bill(c):
    page(c, FULL, 2.3)
    y = 3.5
    for x, n in ((2.0, SHELLS["Na"]), (10.2, SHELLS["Ne"])):
        shells(c, x, y, n, first=0.68, step=0.5, r=0.12, start=90)
        core(c, x, y, 11, r=0.36)
        c.label((x, 1.1), rf"\mathrm{{{'Na' if len(n) == 3 else 'Na^+'}}}:\ \text{{{', '.join(map(str, n))}}}", pos="center")
    electron(c, 12.9, y, 0.14)
    c.text((12.3, y + 0.35), "far away", pos="above", size="footnotesize")
    x0, x1 = 4.45, 7.65
    c.path([(x0, 2.0), (x1, 2.0), (x1, 5.0), (x0, 5.0)], closed=True, color="ink", width=0.9, fill=OUTER)
    c.text((6.05, 4.6), "Bill", pos="center")
    c.segment((x0 + 0.2, 4.25), (x1 - 0.2, 4.25), color="ink", width=0.6)
    c.text((6.05, 3.8), "1 electron of sodium", pos="center", size="footnotesize")
    c.label((6.05, 3.2), rf"{ONE:.3f}\ \mathrm{{eV}}", pos="center")
    c.text((6.05, 2.5), "to pay before it goes", pos="center", size="footnotesize")
    for a, b in ((3.85, 4.35), (7.75, 8.6)):
        c.arrow((a, y), (b, y), color="ink", width=0.9)
    c.text((6.05, 1.1), "a full shell pays nothing", pos="center")
