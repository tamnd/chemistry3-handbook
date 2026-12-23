"""A1, Chapter 9, fig:grv-pag-curve. pAg and pCl against the volume of silver nitrate; they cross at the end."""

import math

from _a1_09 import ANALYTE, STRUT, TITRANT, page, silver_curve
from _a1_numbers import KSP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.85
SUM = -math.log10(KSP["AgCl"])


def pag(v):
    return silver_curve(v, 50.0, 0.1000, {"Cl": 0.0500})


def pcl(v):
    return SUM - pag(v)


assert [round(pcl(v), 2) for v in (12.5, 24.9, 25.0, 25.1)] == [1.70, 3.87, 4.87, 5.87]


@figure("a1-09-pag-curve", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two curves against the volume of silver nitrate from 0 to 50 millilitres. pCl starts at 1.30, climbs slowly, makes a steep step at 25.0 and stays near 8. pAg is its mirror image: it falls from "
            "above 8 to below 2. The two cross at 25.0 millilitres at 4.87.")
def curves(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 50), (0, 10), box=(1.0, 1.1, 12.9, 6.6))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=(0, 2, 4, 6, 8, 10), grid=True)
    c.text((7.0, 0.3), STRUT + "silver nitrate, 0.100 mol/L, in mL", color="mutedtext")
    vs = [0.02 + 0.2 * k for k in range(120)] + [24 + 0.01 * k for k in range(201)] + [26 + 0.3 * k for k in range(81)]
    c.path([f(v, pag(v)) for v in vs if v > 0.3], color=TITRANT, width=1.9)
    c.path([f(v, pcl(v)) for v in vs], color=ANALYTE, width=1.9, dash="dashed")
    c.text(f(11, 8.75), STRUT + "pAg", color=TITRANT)
    c.text(f(41, 8.75), STRUT + "pCl", color=ANALYTE)
    p = f(25, SUM / 2)
    c.circle(p, 0.13, n=24, fill="ink", color="white", width=0.8)
    c.text((p[0] + 0.3, p[1]), STRUT + "25.0 mL, both 4.87", pos="right")
