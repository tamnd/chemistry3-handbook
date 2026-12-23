"""P3, Chapter 12, fig:ext-oxygen-over-oxides. The oxygen in balance with a metal and its oxide."""

import csv
import math

import numpy as np
from _p3_12 import DATA, dot, page, ph, rt, tex, words

from chb.figlib import FULL, figure

COLOURS = "real"
METALS = (("Cu2O", 2, "#A8601C"), ("Fe2O3", 2 / 3, "#BE123C"), ("Al2O3", 2 / 3, "#374151"))
_g = {}
with open(DATA / "oxides" / "extract" / "oxides.csv", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        _g.setdefault(_r["substance"], []).append((float(_r["T_K"]), float(_r["dfG_kJ_per_mol"])))


def pressure(oxide, times, low, high):
    """The temperatures and log10 of the oxygen pressure in bar: ln p = Delta G° of the oxide for one mole of O2 over RT."""
    rows = sorted(_g[oxide])
    fine = [low + 10 * k for k in range(round((high - low) / 10) + 1)]
    gibbs = np.interp(fine, [t for t, _ in rows], [times * g for _, g in rows])
    return fine, [g / rt(t) / math.log(10) for t, g in zip(fine, gibbs, strict=True)]


for _o, _n, _t, _v in (("Cu2O", 2, 1000, -9.97), ("Fe2O3", 2 / 3, 1000, -19.6), ("Al2O3", 2 / 3, 1000, -47.4), ("Al2O3", 2 / 3, 1400, -30.6)):
    _x, _y = pressure(_o, _n, 600, 1500)
    assert abs(_y[_x.index(_t)] - _v) < 0.06


@figure("p3-12-oxygen-over-oxides", size=(FULL, 3.3), kind="graph",
        alt="The pressure of oxygen against the temperature from 600 to 1500 K, on a scale of powers of ten from 10 to the minus 90 to 1 bar. "
            "The line for copper is on top and reaches 10 to the minus 10 at 1000 K. The line for iron is at 10 to the minus 20 "
            "there, and the line for aluminium at 10 to the minus 47. All climb. The air is a level line near the top.")
def oxygen(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (600, 1500), (-90, 8), box=(1.5, 1.0, 10.0, 7.2))
    f.axes("T", "p(\\mathrm{O_2})", "K", "bar", xticks=(600, 800, 1000, 1200, 1400), yticks=(-80, -60, -40, -20, 0),
           yticklabels=("10⁻⁸⁰", "10⁻⁶⁰", "10⁻⁴⁰", "10⁻²⁰", "1"))
    c.segment(f(600, math.log10(0.21)), f(1500, math.log10(0.21)), color="#1F6FB8", width=1.2, dash="dashed")
    words(c, f(620, math.log10(0.21)), "the air, 0.21 bar", pos="above right", color="#1F6FB8", gap=2)
    for oxide, times, colour in METALS:
        t, y = pressure(oxide, times, 600, 1500)
        f.curve((t, y), color=colour, width=1.8)
        dot(c, f(1000, y[t.index(1000)]), colour)
        name = {"Cu2O": "Cu", "Fe2O3": "Fe", "Al2O3": "Al"}[oxide]
        c.text(f(1500, y[-1]), tex(name) + " and " + tex(oxide), pos="right", color=colour, gap=5)
    c.arrow(f(1150, -56), f(1150, -70), color="muted", width=1.0)
    words(c, f(1170, -63), "oxide gives its oxygen", pos="right", color="mutedtext")
