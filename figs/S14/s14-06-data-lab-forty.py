"""S14, Chapter 6, fig:shp-data-lab-forty. Twenty measured angles against the ideal ones."""

import re

from _s14 import MARK, page
from _s14_06 import ANGLE, IDEAL

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

IDEALS = {180: ("CO2", "HCN"), 120: ("BF3", "SO3", "C2H4", "H2CO", "SO2", "O3"),
          109.5: ("CH4", "CCl4", "CHCl3", "CH3Cl", "PH3", "NH3", "NF3", "CH3OH", "H2O", "H2S", "H2Se"), 90: ("SF6",)}
MEASURED = ANGLE | {"CO2": 180, "HCN": 180, "BF3": 120, "SO3": 120, "CCl4": 109.5, "SF6": 90}
MISS = {k: round(MEASURED[k] - i, 1) for i, keys in IDEALS.items() for k in keys}
assert len(MISS) == 20 and sum(abs(m) <= 5 for m in MISS.values()) == 16 and round(IDEAL, 1) == 109.5
TEX = {k: re.sub(r"(\d)", r"_\1", k).replace("H_2CO", "H_2CO") for k in MISS}

SIDE = dict.fromkeys(("SF6", "CH4", "CHCl3", "NH3", "H2O", "BF3", "SO2", "CO2"), "above")


@figure("s14-06-data-lab-forty", size=(FULL, 3.3), kind="graph",
        alt="A graph of twenty points in four columns, for the ideal angles 90, 109.5, 120 and 180 degrees. Upward stands the measured angle minus "
            "the ideal one, from minus 20 to plus 5 degrees. A pale band reaches 5 degrees to each side of zero. Sixteen points lie in it. "
            "Nitrogen trifluoride lies a little below the band, and phosphane, hydrogen sulfide and hydrogen selenide lie far below it.")
def twenty(c):
    page(c, FULL, 3.3)
    slot, gap, x = 0.5, 0.24, 1.75
    f = ph.Frame(c, (0, 1), (-21.5, 6.5), box=(x, 1.25, 13.05, 7.3))
    left, right = f(0, 0)[0], f(1, 0)[0]
    c.path([(left, f(0, -5)[1]), (right, f(0, -5)[1]), (right, f(0, 5)[1]), (left, f(0, 5)[1])], closed=True, fill=tint(MARK, 0.88), color=None)
    c.segment((left, f(0, 0)[1]), (right, f(0, 0)[1]), color=MARK, width=1.1)
    c.arrow((left, 1.25), (left, 7.75), width=0.9)
    for y in (-20, -15, -10, -5, 0, 5):
        c.segment((left - 0.1, f(0, y)[1]), (left, f(0, y)[1]), width=0.8)
        c.label((left - 0.15, f(0, y)[1]), rf"{y}^\circ" if y <= 0 else rf"+{y}^\circ", pos="left", size="footnotesize", gap=1)
    c.text((left + 0.15, 7.7), "measured angle minus ideal angle", pos="right", size="small", gap=0)
    x += gap / 2
    for ideal in (90, 109.5, 120, 180):
        keys = IDEALS[ideal]
        x1 = x + slot * max(len(keys), 1.6)
        for i, k in enumerate(keys):
            q = ((x + x1) / 2 + slot * (i - (len(keys) - 1) / 2), f(0, MISS[k])[1])
            out = abs(MISS[k]) > 5
            c.point(q, color="#BE123C" if out else MARK, r=2.6)
            c.label(q, rf"\mathrm{{{TEX[k]}}}", pos=SIDE.get(k, "below"), size="footnotesize", gap=4)
        c.label(((x + x1) / 2, 0.95), rf"{ideal}^\circ", pos="center", size="small")
        if ideal != 180:
            c.segment((x1 + gap / 2, 1.25), (x1 + gap / 2, 7.2), color="muted", width=0.5, dash="dashed")
        x = x1 + gap
    assert x < right + 0.35, (x, right)
    c.text(((left + right) / 2, 0.35), "ideal angle", size="small")
