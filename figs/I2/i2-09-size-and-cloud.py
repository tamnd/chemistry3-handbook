"""I2, Chapter 9, fig:hsb-cloud. The step from fluoride to chloride against the polarizability of the ion."""

import math

import numpy as np

from _i2_09 import CLOUD, HARD, MIDDLE, SOFT, STEP, STRUT, ion, page

from chb.figlib import FULL, figure

PLACE = {"Cr3+": (0.28, -0.02, "right"), "Fe3+": (-0.18, 0.02, "left"), "Mn2+": (0.12, -0.34, "right"), "Co2+": (0.2, 0.05, "right"), "Ni2+": (-0.05, 0.42, "center"),
         "Cu2+": (-0.1, -0.38, "left"), "Zn2+": (-0.2, 0.1, "left"), "Cd2+": (0.2, 0, "right"), "Ag+": (0.2, 0, "right"), "Hg2+": (-0.2, 0, "left"), "Sn2+": (-0.22, 0, "left"),
         "Pb2+": (-0.22, -0.2, "left")}


def rank(v):
    s = sorted(v)
    return [s.index(x) for x in v]


def agree(some):
    """Spearman's number for two orders: 1 for the same order."""
    return float(np.corrcoef(rank([CLOUD[m] for m in some]), rank([STEP[m] for m in some]))[0, 1])


@figure("i2-09-size-and-cloud", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A graph with the polarizability from 1 to 16 to the right and the step from fluoride to chloride upwards. Ten ions rise from chromium and iron(III) at the lower left "
            "over cobalt, nickel, copper, zinc and manganese to cadmium, silver and mercury. Tin(II) and lead(II) lie far below at the right.")
def cloud(c):
    page(c, FULL, 2.75)
    assert set(CLOUD) == set(STEP)
    assert round(agree(list(STEP)), 2) == 0.54 and round(agree([m for m in STEP if m not in ("Sn2+", "Pb2+")]), 2) == 0.82
    x0, y0, w, h = 1.2, 1.1, 11.8, 5.2
    at = lambda a, s: (x0 + w * math.log2(a) / 4.15, y0 + h * (s + 6) / 13)
    c.polygon([at(1.35, -5.9), at(2.6, -5.9), at(11.5, 4.2), at(7.0, 6.9), at(5.4, 5.6), at(1.35, -3.6)], fill="#EEF2F7", color=None, layer=0)
    c.segment((x0, y0), (x0 + w, y0), width=0.8)
    c.segment((x0, y0), (x0, y0 + h), width=0.8)
    c.segment(at(1, 0), (x0 + w, at(1, 0)[1]), color="muted", width=0.8, dash="dashed")
    for a in (1, 2, 4, 8, 16):
        c.segment(at(a, -6), (at(a, -6)[0], y0 - 0.08), width=0.8)
        c.text((at(a, -6)[0], y0 - 0.32), str(a), gap=0, size="footnotesize", tick=True)
    for s in (-5, 0, 5):
        c.segment((x0 - 0.08, at(1, s)[1]), (x0, at(1, s)[1]), width=0.8)
        c.label((x0 - 0.14, at(1, s)[1]), str(s) if s <= 0 else f"+{s}", pos="left", gap=0, size="footnotesize", tick=True)
    c.text((x0 + w, 0.32), STRUT + "polarizability of the ion, in cubic Bohr radii: a loose cloud", pos="left", gap=0)
    c.text((x0 - 0.1, y0 + h + 0.28), STRUT + "step from fluoride to chloride", pos="right", gap=0)
    for m, a in CLOUD.items():
        s, odd = STEP[m], m in ("Sn2+", "Pb2+")
        p = at(a, s)
        hue = "#BE123C" if odd else HARD if s < -4 else SOFT if s > 0 else MIDDLE
        c.circle(p, 0.1, n=40, fill="white" if odd else hue, color=hue, width=1.4)
        dx, dy, side = PLACE[m]
        c.label((p[0] + dx, p[1] + dy), ion(m), pos=side, gap=0, color="#475569" if hue == MIDDLE else hue, halo=m == "Ni2+")
    c.text((12.9, at(1, -4.4)[1]), STRUT + "two that do not follow", pos="left", gap=0, color="#BE123C")
