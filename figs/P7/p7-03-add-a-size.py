"""P7, Chapter 3, fig:com-add-a-size. The law with three sizes, and two measured salts."""

import math

from _p7 import STRUT, page
from _p7_03 import gamma, names, salt

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

XS = [0.7072 * k / 160 for k in range(1, 161)]


@figure("p7-03-add-a-size", size=(FULL, 3.0), kind="graph",
        alt="The activity coefficient against the root of the ionic strength, from 0 to 0.71. Three curves leave 1 together and end at 0.44 without a "
            "size, 0.55 with 0.20 nm and 0.70 with 0.60 nm. The open squares of potassium nitrate follow the curve of 0.20 nm. The dots of "
            "hydrochloric acid follow 0.60 nm and at the end lie above it.")
def size(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 0.72), (0.4, 1), box=(1.5, 1.35, 10.9, 6.5))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6), yticks=(0.4, 0.6, 0.8, 1), over=0.15)
    names(c, f, r"$\sqrt{I_m}$, with $I_m$ in mol/kg", "activity coefficient", down=0.85, up=0.25)
    for a, dash, words in ((0, "solid", "no size"), (0.2, "dashed", "0.20 nm"), (0.6, "dotted", "0.60 nm")):
        f.curve(([0, *XS], [1] + [gamma(x * x, a) for x in XS]), dash=dash, width=1.5 if dash == "solid" else 1.3)
        c.text(f(0.725, gamma(0.5, a)), STRUT + words, pos="right", gap=2)
    for name, square in (("hcl", False), ("kno3", True)):
        for m, g in salt(name):
            if m > 0.5:
                continue
            x, y = f(math.sqrt(m), g)
            if square:
                c.path([(x - 0.08, y - 0.08), (x + 0.08, y - 0.08), (x + 0.08, y + 0.08), (x - 0.08, y + 0.08)], closed=True, width=0.9,
                       fill="white", layer=MARK)
            else:
                c.circle((x, y), 0.08, fill="ink", layer=MARK)
    c.text(f(0.5, 0.82), r"$\mathrm{HCl}$")
    c.text(f(0.43, 0.58), r"$\mathrm{KNO_3}$", pos="left", gap=0)
