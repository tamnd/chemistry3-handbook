r"""Shared by the figures of T4, Chapter 7: ions as discs, bands whose width is a mass, graphs, and the numbers of the chapter.

    ion(c, 3.0, 2.0, "Na")                                   # a sodium ion, blue
    f = graph(c, (0, 8), (0, 4), (1.6, 1.2, 9.0, 5.0), (0, 2, 4), (0, 2, 4), "current", "voltage")
    band(c, (2, 5), (6, 4), 0.6, SODA_INK)                   # a stream that is 0.6 cm wide

What a figure tells about a real plant has a source in its caption. The curves of the voltage and of the ring are models, and the figure says so.
"""

import math
import re

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LINE, MAIN, MARK, MASS, RIGHT, ROUND, STRUT, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_numbers import FARADAY, molar, power

from chb.figlib import physics as ph

SALT_INK, CHLORINE_INK, SODA_INK, HYDROGEN_INK = "#2563A8", "#4D7C0F", "#B4452C", "#64748B"
IONS = {"Na": ("$\\mathrm{Na^+}$", SALT_INK), "Cl": ("$\\mathrm{Cl^-}$", CHLORINE_INK), "OH": ("$\\mathrm{OH^-}$", SODA_INK), "H": ("$\\mathrm{H^+}$", "#7C3AED"),
        "NH4": ("$\\mathrm{NH_4^+}$", "#0E7490"), "HCO3": ("$\\mathrm{HCO_3^-}$", "#8F5B00"), "Hg": ("$\\mathrm{Hg}$", "#6B7280")}

# ------------------------------------------------------------------------------------------ the numbers of the chapter
FORMATION = {"H2O": (-285.83, -237.13), "OH": (-229.99, -157.24), "Cl": (-167.16, -131.23)}            # kJ/mol at 25 deg C, enthalpy and Gibbs energy [@wagman1968]
HEAT, GIBBS = ((2 * FORMATION["OH"][k] - 2 * FORMATION["Cl"][k] - 2 * FORMATION["H2O"][k]) for k in (0, 1))
LEAST = 1000 * GIBBS / (2 * FARADAY)
assert round(GIBBS) == 422 and round(HEAT) == 446 and round(LEAST, 2) == 2.19 and round(1000 * HEAT / (2 * FARADAY), 2) == 2.31
PER_VOLT = {"chlorine": power(1.0), "caustic soda": power(1.0) * molar("Cl2") / (2 * molar("NaOH"))}   # kWh for one tonne and one volt
assert [round(x) for x in PER_VOLT.values()] == [756, 670]
CELL = {"volts": 3.10, "current": 7.0, "kWh": 2130}                                                    # a cell of today, for one tonne of caustic soda [@botte2014]
SHARE_USED = PER_VOLT["caustic soda"] * CELL["volts"] / CELL["kWh"]
assert round(SHARE_USED, 3) == 0.975
A_DAY = 1e5 * 86400 / (2 * FARADAY) * molar("Cl2") / 1e6                                               # tonnes of chlorine from 100,000 A
assert round(A_DAY, 2) == 3.17
SOLUBLE = {  # grams in 100 g of water at 0, 10, 20, 30, 40, 50, 60 deg C [@wikipediasolubilitytable2026]
    "NaCl": (35.65, 35.72, 35.89, 36.09, 36.37, 36.69, 37.04), "NH4Cl": (29.4, 33.2, 37.2, 41.4, 45.8, 50.4, 55.3),
    "NaHCO3": (7, 8.1, 9.6, 11.1, 12.7, None, 16), "NH4HCO3": (11.9, 16.1, 21.7, 28.4, 36.6, None, 59.2)}
MOLAR = {"NaCl": molar("NaCl"), "NH4Cl": molar("NH4Cl"), "NaHCO3": molar("NaHCO3"), "NH4HCO3": molar("NH5CO3")}
FITS = {s: 10 * SOLUBLE[s][2] / MOLAR[s] for s in SOLUBLE}                                             # mol in 1 kg of water at 20 deg C
assert [round(x, 2) for x in FITS.values()] == [6.14, 6.95, 1.14, 2.74]


def cell_volts(current, gap):
    """The model of the chapter: a cell voltage from the current for each square metre in kA and the gap between the electrodes in mm."""
    return 2.40 + current * (0.10 + 0.017 * gap)


assert round(cell_volts(7, 0), 2) == 3.10


def falls_out(each):
    """How many of `each` mol of sodium ions and hydrogencarbonate ions in 1 kg of water become crystals, if the product of the two stays that of the salt alone."""
    return each - FITS["NaHCO3"]


# ------------------------------------------------------------------------------------------ drawing
def chem(text):
    """A formula or an equation, written as in "2NaCl + H2O -> Cl2", as a formula of a figure."""
    text = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", text)
    text = text.replace("->", r"\;\rightarrow\;").replace(" + ", r"\,+\,")
    return r"$\mathrm{" + text + "}$"


def ion(c, x, y, name, r=0.27, ghost=False):
    """An ion as a disc with its formula. A ghost is an ion that was there before."""
    what, ink = IONS[name]
    c.circle((x, y), r, fill="#ffffff" if ghost else tint(ink, 0.72), color=ink, width=0.9, dash="dashed" if ghost else "solid")
    c.text((x, y), r"\scriptsize " + what, pos="center", gap=0)


def two(c, x, y, name, r=0.2):
    """A molecule of two equal atoms: chlorine or hydrogen."""
    ink = {"Cl2": CHLORINE_INK, "H2": HYDROGEN_INK}[name]
    r = r if name == "Cl2" else 0.65 * r
    for s in (-0.8, 0.8):
        c.circle((x + s * r, y), r, fill=tint(ink, 0.5), color=ink, width=0.9)


def electron(c, x, y, r=0.13):
    """An electron on its way through the wire."""
    c.circle((x, y), r, fill=ENERGY, color=ENERGY, width=0.6)
    c.text((x, y), r"\tiny $-$", pos="center", color="#ffffff", gap=0)


def water(c, x0, y0, x1, y1, ink=SALT_INK, k=0.9):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, k), color=None, layer=BACK)


def panel(c, x0, y0, x1, y1, ink=GREY, k=0.96, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(ink, k), color=ink, width=width)


def band(c, p, q, wide, ink, wide2=None, k=0.45, bend=0.5):
    """A stream from p to q, both in the middle of its end. The width of the band is an amount."""
    wide2 = wide if wide2 is None else wide2
    n, up, down = 40, [], []
    for i in range(n + 1):
        t = i / n
        s = t * t * (3 - 2 * t)
        x, y, w = p[0] + t * (q[0] - p[0]), p[1] + s * (q[1] - p[1]), wide + s * (wide2 - wide)
        up.append((x, y + w / 2))
        down.append((x, y - w / 2))
    c.polygon(up + down[::-1], fill=tint(ink, k), color=None, layer=FILL)
    c.path(up, color=ink, width=0.6)
    c.path(down, color=ink, width=0.6)


def graph(c, xr, yr, box, xt, yt, x="", y="", xl=None, yl=None, down=0.8, up=0.35, grid=True):
    """The two axes with the words for x below and those for y above on the left. Gives the frame: f(a, b) is a point of the page."""
    f = ph.Frame(c, xr, yr, box=box)
    f.axes("", "", "", "", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl, over=0.15, grid=grid)
    if x:
        words(c, (box[0] + box[2]) / 2, box[1] - down, x)
    if y:
        words(c, box[0] - 0.4, box[3] + up, y, pos="right")
    return f


def bars(c, f, x0, x1, low, high, ink, k=0.45, dash="solid"):
    """One bar of a graph from low to high."""
    a, b = f(x0, low), f(x1, high)
    c.polygon([(a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1])], fill=tint(ink, k), color=ink, width=0.9, dash=dash)


def works(c, x, y, s=1.0, ink=GREY, smoke=False):
    """A works from far away: a hall with a saw roof and one chimney. (x, y) is the lower left corner."""
    roof = [(0, 0), (0, 0.7), (0.45, 1.0), (0.45, 0.7), (0.9, 1.0), (0.9, 0.7), (1.35, 1.0), (1.35, 0)]
    c.polygon([(x + s * a, y + s * b) for a, b in roof], fill=tint(ink, 0.75), color=ink, width=0.9)
    c.polygon([(x + s * a, y + s * b) for a, b in ((1.5, 0), (1.56, 2.0), (1.76, 2.0), (1.82, 0))], fill=tint(ink, 0.6), color=ink, width=0.9)
    if smoke:
        for k in range(4):
            c.circle((x + s * (1.7 + 0.35 * k), y + s * (2.2 + 0.16 * k)), s * (0.14 + 0.06 * k), fill=tint(ink, 0.8), color=ink, width=0.5)


def tree(c, x, y, s=1.0, bare=False):
    """An apple tree, with leaves or without."""
    c.path([(x, y), (x, y + 0.55 * s)], color="#7C5A2E", width=1.6)
    if bare:
        for a, b in ((-0.3, 0.95), (-0.12, 1.1), (0.12, 1.05), (0.32, 0.9)):
            c.path([(x, y + 0.45 * s), (x + a * s, y + b * s)], color="#7C5A2E", width=1.0)
    else:
        for a, b in ((-0.2, 0.75), (0.2, 0.75), (0, 1.0)):
            c.circle((x + a * s, y + b * s), 0.27 * s, fill=tint("#15803D", 0.6), color="#15803D", width=0.6)


def house(c, x, y, s=1.0):
    c.polygon([(x, y), (x + 0.6 * s, y), (x + 0.6 * s, y + 0.45 * s), (x + 0.3 * s, y + 0.8 * s), (x, y + 0.45 * s)], fill=tint(GONE, 0.8), color="ink", width=0.8)


def cell(c, x0, y0, x1, y1, wires=0.45, wall=True):
    """A cell from the side: the side of the chlorine on the left, that of the soda on the right, two electrodes with their wires, and the wall in the middle."""
    m = (x0 + x1) / 2
    water(c, x0, y0, m, y1 - 0.25, CHLORINE_INK, 0.88)
    water(c, m, y0, x1, y1 - 0.25, SODA_INK, 0.9)
    c.path([(x0, y1), (x0, y0), (x1, y0), (x1, y1)], color="ink", width=1.4)
    for x in (x0 + 0.35, x1 - 0.35):
        c.segment((x, y0 + 0.3), (x, y1 + wires), color=GREY, width=2.6)
    if wall:
        c.segment((m, y0), (m, y1), color=ROUND, width=2.2, dash="dashed")
    return m


__all__ = ["A_DAY", "BACK", "CELL", "CHLORINE_INK", "ENERGY", "FARADAY", "FILL", "FITS", "GIBBS", "GONE", "GREY", "HEAT", "HYDROGEN_INK", "IONS", "LEAST", "LINE", "MAIN", "MARK", "MASS", "MOLAR",
           "PER_VOLT", "RIGHT", "ROUND", "SALT_INK", "SHARE_USED", "SODA_INK", "SOLUBLE", "STRUT", "WRONG", "arrow", "band", "bars", "cell", "cell_volts", "chem", "cross", "diamond", "dot", "dotted_box", "electron",
           "falls_out", "graph", "hook", "house", "ion", "math", "molar", "page", "panel", "power", "says", "stream", "tint", "tonne", "tree", "two", "unit", "water", "words", "works"]
