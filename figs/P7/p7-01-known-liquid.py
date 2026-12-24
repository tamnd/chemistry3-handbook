"""P7, Chapter 1, fig:mob-known-liquid. The three standard solutions of potassium chloride from 0 to 50 degrees Celsius."""

import math

from _p7 import STRUT, measured, page
from _p7_01 import names, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TABLE = rows("kcl-standard", "table-4")
COLUMNS = ("m0.01_uS_cm", "m0.1_uS_cm", "m1_uS_cm")


@figure("p7-01-known-liquid", size=(FULL, 3.0), kind="graph",
        alt="The conductivity in siemens per metre against the temperature from 0 to 50 degrees Celsius, on a scale with powers "
            "of ten. Three rows of points rise slowly and stay almost parallel. At 25 degrees they are at 0.14, 1.28 and 10.9 "
            "for 0.01, 0.1 and 1 mole of potassium chloride in a kilogram of water.")
def known(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 50), (-1.3, 1.3), box=(1.5, 1.15, 10.0, 6.6))
    ticks = [math.log10(m * 10**p) for p in (-1, 0, 1) for m in (1, 2, 5) if -1.3 <= math.log10(m * 10**p) <= 1.3]
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40, 50), yticks=ticks,
           yticklabels=[f"{10**t:g}" for t in ticks], over=0.2)
    names(c, f, "temperature in °C", "conductivity in S/m", up=0.35)
    for col, (words, colour, dash) in zip(COLUMNS, (("0.01 mol/kg", "#1D4ED8", "dotted"), ("0.1 mol/kg", "#B45309", "dashed"), ("1 mol/kg", "#0D9488", "solid")), strict=True):
        pts = [(float(r["t_C"]), 1e-4 * float(r[col])) for r in TABLE if r[col]]
        at25 = dict(pts)[25.0]
        assert round(at25, 3) in (0.141, 1.282, 10.862), at25
        line = [f(t, math.log10(k)) for t, k in pts]
        c.path(line, color=colour, width=1.0, dash=dash)
        measured(c, line, colour, r=0.075)
        c.text((line[-1][0] + 0.25, line[-1][1] + 0.0), STRUT + words, pos="right", color=colour, gap=0)
