"""S14, Chapter 6, fig:shp-data-lab-forty. Twenty measured angles against the ideal ones."""

from _s14 import MARK, page
from _s14_06 import ANGLE, IDEAL

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

IDEALS = {180: ("CO2", "HCN"), 120: ("BF3", "SO3", "C2H4", "H2CO", "SO2", "O3"),
          109.5: ("CH4", "CCl4", "CHCl3", "CH3Cl", "NH3", "NF3", "PH3", "CH3OH", "H2O", "H2S", "H2Se"), 90: ("SF6",)}
MEASURED = ANGLE | {"CO2": 180, "HCN": 180, "BF3": 120, "SO3": 120, "CCl4": 109.5, "SF6": 90}
MISS = {k: round(MEASURED[k] - i, 1) for i, keys in IDEALS.items() for k in keys}
assert len(MISS) == 20 and sum(abs(m) <= 5 for m in MISS.values()) == 16 and round(IDEAL, 1) == 109.5
APART = 0.62                                                 # degrees between two points with one ideal angle


@figure("s14-06-data-lab-forty", size=(FULL, 3.1), kind="graph",
        alt="A graph with the ideal angle across and the measured angle upward, both from 80 to 190 degrees, with a line of perfect forecasts "
            "and a pale band of 5 degrees on each side. Sixteen of twenty points lie in the band. Nitrogen trifluoride lies a little below "
            "it, and phosphane, hydrogen sulfide and hydrogen selenide lie far below it.")
def twenty(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (80, 190), (80, 190), box=(1.7, 1.25, 12.6, 7.2))
    c.path([f(80, 80), f(85, 80), f(190, 185), f(190, 190), f(185, 190), f(80, 85)], closed=True, fill=tint(MARK, 0.86), color=None)
    f.axes(r"\text{ideal angle}", r"\text{measured angle}", r"^\circ", r"^\circ", xticks=[90, 109.5, 120, 180], yticks=[90, 100, 110, 120, 140, 160, 180], grid=False)
    c.path([f(80, 80), f(190, 190)], color=MARK, width=1.0)
    for ideal, keys in IDEALS.items():
        row = sorted(keys, key=lambda k: -MEASURED[k])
        for i, k in enumerate(row):
            x = ideal + APART * (i - (len(row) - 1) / 2)
            out = abs(MISS[k]) > 5
            f.point(x, MEASURED[k], color="#BE123C" if out else MARK, r=2.4)
            if out:
                tex = {"NF3": "NF_3", "PH3": "PH_3", "H2S": "H_2S", "H2Se": "H_2Se"}[k]
                side, dy = ("left", 0.0) if k in ("NF3",) else ("right", {"PH3": 0.28, "H2S": 0.0, "H2Se": -0.28}[k])
                p = f(x, MEASURED[k]) if side == "left" else f(116.5, MEASURED[k]) + (0, dy)
                if side == "right":
                    c.segment(f(x, MEASURED[k]) + (0.1, 0), p, color="muted", width=0.5)
                c.label(p, rf"\mathrm{{{tex}}}\;({MISS[k]:.1f}^\circ)".replace("-", "-"), pos=side, size="footnotesize", gap=4 if side == "left" else 2)
    c.text(f(151, 157), "perfect forecast", pos="above left", size="footnotesize", color=MARK)
    c.text(f(150, 138), "band of 5° on each side", pos="below right", size="footnotesize", color="mutedtext")
