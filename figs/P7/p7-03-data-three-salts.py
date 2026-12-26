"""P7, Chapter 3, fig:com-data-three-salts. The three salts of the table with the limiting law."""

import math

from _p7 import STRUT, page
from _p7_03 import REACH, names, salt, thick

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph


def lg(g):
    return math.log10(g)


@figure("p7-03-data-three-salts", size=(FULL, 2.9), kind="graph",
        alt="The logarithm of the activity coefficient against the root of the molality, from 0 to 0.71. A straight line falls from 0 to -0.36. Three rows of "
            "points begin on it. At 0.71 hydrochloric acid has -0.12, sodium chloride -0.17 and potassium nitrate -0.26.")
def three(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 0.72), (-0.4, 0), box=(1.7, 1.35, 10.9, 6.2))
    f.axes("", "", "", "", xticks=(0, 0.2, 0.4, 0.6), yticks=(-0.4, -0.3, -0.2, -0.1, 0), over=0.15)
    names(c, f, r"$\sqrt{m}$, with $m$ in mol/kg", r"$\lg\gamma_\pm$", down=0.85, up=0.25)
    ends = [0, 0.7071]
    f.curve((ends, [0, lg(math.exp(-REACH / (2 * thick(0.5))))]), width=1.4)
    c.text(f(0.725, lg(math.exp(-REACH / (2 * thick(0.5))))), STRUT + "limiting law", pos="right", color="accent", gap=2)
    for name, words in (("hcl", "HCl"), ("nacl", "NaCl"), ("kno3", "KNO_3")):
        for m, g in salt(name):
            if m > 0.5:
                continue
            x, y = f(math.sqrt(m), lg(g))
            if name == "kno3":
                c.path([(x - 0.08, y - 0.08), (x + 0.08, y - 0.08), (x + 0.08, y + 0.08), (x - 0.08, y + 0.08)], closed=True, width=0.9,
                       fill="white", layer=MARK)
            else:
                c.circle((x, y), 0.08, fill="ink" if name == "hcl" else "white", width=0.9, layer=MARK)
        c.label((x + 0.15, y), rf"\mathrm{{{words}}}", pos="right", gap=2)
