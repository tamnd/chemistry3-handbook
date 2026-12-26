"""P5, Chapter 6, fig:nmd-tired. The tired bond of OH takes more from the first step of H than from that of D."""

import math

from _p5 import GREY, SHAKE, page, says
from _p5_06 import D, H, O16, SWING

from chb.figlib import figure

PURE, TIRED, REST = 3737.8, 84.88, 96.97          # OH, huberherzberg2026: cm-1, cm-1, pm
MASS = {"H": H * O16 / (H + O16), "D": D * O16 / (D + O16)}
RATIO = MASS["D"] / MASS["H"]
STEEP = math.sqrt(2 * MASS["H"] * TIRED) / SWING   # 1/pm
DEPTH = PURE**2 / 4 / TIRED


def valley(r):
    return DEPTH * (1 - math.exp(-STEEP * (r - REST))) ** 2


def level(n, name, tired=True):
    w, x = (PURE, TIRED) if name == "H" else (PURE / math.sqrt(RATIO), TIRED / RATIO)
    return w * (n + 0.5) - (x * (n + 0.5) ** 2 if tired else 0)


assert abs(level(1, "H") - level(0, "H") - 3568.0) < 0.1 and abs(level(1, "D") - level(0, "D") - 2631.2) < 0.2


def ends(e):
    s = math.sqrt(e / DEPTH)
    return REST - math.log(1 + s) / STEEP, REST - math.log(1 - s) / STEEP


@figure("p5-06-why-one-percent", size=(5.3, 2.9), kind="graph",
        alt="Left, the valley of the O-H bond against its length, with a dashed curve for a spring that never gets tired. Two levels of H and two levels of D lie in the valley; those of H lie higher and reach farther. Right, the first step for H and for D as arrows. For H it is 3738 without and 3568 with the tired bond, a loss of 170. For D it is 2721 and 2631, a loss of 90.")
def why(c):
    page(c, 5.3, 2.9)
    fx, fy = lambda r: 1.0 + (r - 70) / 65 * 5.6, lambda e: 1.2 + e / 7200 * 5.4
    c.segment((1.0, 1.2), (6.6, 1.2), width=0.8)
    for t in (80, 100, 120):
        c.segment((fx(t), 1.2), (fx(t), 1.1), width=0.8)
        c.text((fx(t), 1.08), rf"\strut {t}", pos="below", size="small", gap=0)
    c.text((3.8, 0.62), r"\strut length of the bond in pm", pos="below", size="small", gap=0)
    stiff = PURE**2 / 4 / TIRED * STEEP**2
    c.path([(fx(REST + d), fy(stiff * d * d)) for d in [-19.4 + 38.8 * k / 80 for k in range(81)]], color=GREY, width=1.0, dash="dashed")
    c.path([(fx(r), fy(valley(r))) for r in [79.5 + 49 * k / 120 for k in range(121)] if valley(r) < 7000], color="ink", width=1.6)
    for name, colour in (("H", SHAKE), ("D", "#7E22CE")):
        for n in (0, 1):
            a, b = ends(level(n, name))
            c.segment((fx(a), fy(level(n, name))), (fx(b), fy(level(n, name))), color=colour, width=1.5)
            c.text((fx(b), fy(level(n, name))), rf"\strut {name}", pos="right", size="small", color=colour, gap=3)
    base, rise = 1.2, 5.4 / 4400
    for x, name, colour in ((8.4, "H", SHAKE), (11.3, "D", "#7E22CE")):
        pure, real = PURE / (1 if name == "H" else math.sqrt(RATIO)), level(1, name) - level(0, name)
        c.arrow((x, base), (x, base + rise * pure), color=GREY, width=1.2, dash="dashed")
        c.arrow((x + 0.7, base), (x + 0.7, base + rise * real), color=colour, width=1.8)
        c.text((x - 0.08, base + rise * pure * 0.6), rf"\strut {pure:.0f}", pos="left", size="small", color="mutedtext", gap=0)
        c.text((x + 0.8, base + rise * real * 0.6), rf"\strut {real:.0f}", pos="right", size="small", gap=0)
        c.text((x + 0.35, base + rise * pure + 0.32), rf"\strut {name}: loses {100 * (1 - real / pure):.1f} \%", size="small")
    c.segment((7.4, base), (12.9, base), width=0.8)
    c.text((10.1, 0.95), r"\strut the first step in cm$^{-1}$", size="small")
    says(c, 13.2, 0.25, "calculated from the constants of OH")
