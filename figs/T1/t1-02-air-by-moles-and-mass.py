"""T1, Chapter 2, Section 3. Dry air as two bars, from the numbers of the example."""

from _t1 import GREY, MASS, SUGAR, page, words
from _t1_02 import bar

from chb.figlib import FULL, figure

H = 2.0
AIR = {"N2": (78.08, 28.014), "O2": (20.95, 31.998), "Ar": (0.93, 39.95), "CO2": (0.04, 44.009)}
TOTAL = sum(y * m for y, m in AIR.values())
BY_MASS = {k: 100 * y * m / TOTAL for k, (y, m) in AIR.items()}
assert [f"{v:.1f}" for v in BY_MASS.values()] == ["75.5", "23.1", "1.3", "0.1"]


@figure("t1-02-air-by-moles-and-mass", size=(FULL, H), kind="graph",
        alt="Two bars of the same length for dry air. By moles: nitrogen 78.08 percent, oxygen 20.95, argon 0.93, carbon dioxide 0.04. By mass: nitrogen 75.5, oxygen 23.1, argon 1.3, carbon dioxide 0.1. The border between nitrogen and oxygen moves to the left.")
def way(c):
    page(c, FULL, H)
    x, w, cut = 0.4, 12.6, []
    for y, at, name, part, digits in ((3.1, 1.3, "counted: percent of the molecules", {k: v[0] for k, v in AIR.items()}, 2),
                                  (1.2, -0.35, "weighed: percent of the mass", BY_MASS, 1)):
        s = sum(part.values())
        rest = part["Ar"] + part["CO2"]
        bar(c, x, y, w, 0.95, [(part["N2"] / s, MASS, f"nitrogen {part['N2']:.{digits}f}"), (part["O2"] / s, SUGAR, f"oxygen {part['O2']:.{digits}f}"),
                               (rest / s, GREY, None)])
        words(c, x, y + at, name, pos="right", colour="mutedtext")
        words(c, x + w, y + at, f"argon {part['Ar']:.{digits}f}, carbon dioxide {part['CO2']:.{digits}f}", pos="left", colour="mutedtext")
        cut.append((x + w * part["N2"] / s, y))
    (xa, ya), (xb, yb) = cut
    c.segment((xa, ya), (xb, yb + 0.95), color=MASS, width=0.9, dash="dashed")
