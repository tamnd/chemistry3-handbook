"""P1, Chapter 14, fig:sti-lab-four-rulers. The data lab: the gaps at period 2 with two rulers, and the heat of boiling."""

import numpy as np
from _p1_14 import BOIL, COLD, GROUPS, HOT, PULL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

NAMES = {g: names for g, names in GROUPS}
SHOWN = {"14": r"\mathrm{CH_4}", "15": r"\mathrm{NH_3}", "16": r"\mathrm{H_2O}", "17": r"\mathrm{HF}"}
STYLE = {"14": "muted", "15": COLD, "16": PULL, "17": HOT}
AXES = ((2, 3, 4, 5), (10, 18, 36, 54))                 # the number of the period, and the number of electrons


def miss(axis, y):
    """The lightest value minus the least-squares line through the others, read at the lightest place."""
    return y[0] - np.polyval(np.polyfit(axis[1:], y[1:], 1), axis[0])


@figure("p1-14-lab-four-rulers", size=(FULL, 3.3), panels=2, ratios=(1.0, 1.0), aspect="auto", kind="graph",
        alt="Left: the gap between the boiling point at period 2 and the guess of a ruler, with two rulers for each molecule. "
            "The two controls are below zero: methane at minus 18 and minus 35 degrees, neon at minus 19 and minus 41. "
            "Ammonia has 93 and 73, water 193 and 177, hydrogen fluoride 132 and 118. Right: the heat of boiling against "
            "the period. Water has 41 kilojoules per mole, far above its line at 16. Methane, 8, is near its line. Hydrogen "
            "fluoride, 7.5, is below its line at 14.")
def lab_four_rulers(a, b):
    f = ph.Frame(a, (0.4, 5.6), (-65, 225))
    f.axes("", r"\mathrm{gap}", "", "degrees", xticks=(), yticks=(-50, 0, 50, 100, 150, 200), grid=False)
    a.segment(f(0.4, 0), f(5.6, 0), color="ink", width=0.8)
    rows = [("14", [BOIL[n][2] for n in NAMES["14"]]),
            ("Ne", [27.10 - 273.15] + [BOIL[n][2] for n in ("argon", "krypton", "xenon")])]
    rows += [(g, [BOIL[n][2] for n in NAMES[g]]) for g in ("15", "17", "16")]
    want = {"14": (-18, -35), "Ne": (-19, -41), "15": (93, 73), "16": (193, 177), "17": (132, 118)}
    for x, (g, t) in enumerate(rows, 1):
        colour, gaps = STYLE.get(g, "muted"), [miss(axis, t) for axis in AXES]
        assert tuple(round(v) for v in gaps) == want[g], (g, gaps)
        a.segment(f(x - 0.14, 0), f(x - 0.14, gaps[0]), color=colour, width=1.4)
        a.segment(f(x + 0.14, 0), f(x + 0.14, gaps[1]), color=colour, width=1.4, dash="dashed")
        f.point(x - 0.14, gaps[0], color=colour)
        f.point(x + 0.14, gaps[1], color=colour, hollow=True)
        top = max(*gaps, 0)
        a.label(f(x, top), SHOWN.get(g, r"\mathrm{Ne}"), pos="above", color=colour, gap=6)
    a.text(f(0.55, 208), "full: against the period", pos="right", size="footnotesize")
    a.text(f(0.55, 190), "hollow: against electrons", pos="right", size="footnotesize")
    a.text(f(1.5, 40), "controls", pos="center", size="footnotesize", color="muted")
    a.caption = "the gaps at period 2"

    h = ph.Frame(b, (1.6, 5.9), (0, 45))
    h.axes(r"\mathrm{period}", r"\Delta H", "", "kJ/mol", xticks=(2, 3, 4, 5), yticks=(0, 10, 20, 30, 40), grid=False)
    for g in ("14", "16", "17"):
        y = [BOIL[n][3] for n in NAMES[g]]
        p = np.polyfit((3, 4, 5), y[1:], 1)
        assert abs(miss(AXES[0], y) - {"14": -0.41, "16": 24.80, "17": -6.70}[g]) < 0.01
        b.path([h(x, np.polyval(p, x)) for x in (2, 5)], color=STYLE[g], width=1.0, dash="dashed")
        h.point(2, np.polyval(p, 2), color=STYLE[g], hollow=True)
        for n, v in enumerate(y):
            h.point(n + 2, v, color=STYLE[g])
    b.label(h(2, BOIL["water"][3]), SHOWN["16"], pos="right", color=PULL, gap=6)
    b.label(h(2, BOIL["hydrogen fluoride"][3]), SHOWN["17"], pos="below", color=HOT, gap=6)
    b.label(h(2, BOIL["methane"][3]), SHOWN["14"], pos="right", color="muted", gap=8)
    ends = (("14", "stannane", "SnH_4", -0.9), ("16", "hydrogen telluride", "H_2Te", 0), ("17", "hydrogen iodide", "HI", 0.7))
    for g, name, last, up in ends:
        b.label(h(5, BOIL[name][3] + up), rf"\mathrm{{{last}}}", pos="right", color=STYLE[g], gap=5)
    b.caption = "the heat of boiling"
