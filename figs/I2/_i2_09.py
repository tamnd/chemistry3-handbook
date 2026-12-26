"""Shared by the figures of I2, Chapter 9: the constants of data/I2/halide-constants, the classes, the four halides on one axis, a map of
the metals, and the bars of heat and freedom.

    TABLE["first"]["Hg2+"]["I"]          # 13.409, for an ionic strength of 0
    at = halides(c, 1.0, 0.8, 6.0, 5.0, -5, 14, 5)          # F, Cl, Br, I to the right and log K1 upwards
    row(c, at, "Hg2+", "ink")                               # one metal; a hollow mark was measured above 0.5 mol/L or has no conditions
    push("Al3+", "F")                                       # -dG, -dH and T dS in kJ/mol

A colour never stands without its letter: H for hard and for heat has a word beside it. Run the file to check the numbers.
"""

import csv
import math
from pathlib import Path

from _i2 import DISC, FREED, METAL, STRUT, page, tint

from chb.figlib.ptable import cell

EXTRACT = Path(__file__).resolve().parents[2] / "data/I2/halide-constants/extract"
FOUR = ("F", "Cl", "Br", "I")
WHICH = {"minteq.v4.dat": "first", "wateq4f.dat": "second", "llnl.dat": "third"}
HARD, MIDDLE, SOFT = "#0F6868", "#64748B", "#7C3AED"
HEAT, FREEDOM = "#C2410C", FREED
OXYGEN, SULFUR = "#C2410C", "#A16207"
GREY = "#94A3B8"
HALIDE = {"F": "#4D7C0F", "Cl": "#15803D", "Br": "#9A3412", "I": "#6B21A8"}
RT = 8.314462618e-3 * 298.15
POWER = math.log(10) * RT                          # one power of ten in kJ/mol at 25 degrees

NAME = {"Na+": "sodium(I)", "Mg2+": "magnesium(II)", "Ca2+": "calcium(II)", "Al3+": "aluminium(III)", "Cr3+": "chromium(III)", "Mn2+": "manganese(II)",
        "Fe3+": "iron(III)", "Fe2+": "iron(II)", "Co2+": "cobalt(II)", "Ni2+": "nickel(II)", "Cu2+": "copper(II)", "Cu+": "copper(I)",
        "Zn2+": "zinc(II)", "Ag+": "silver(I)", "Cd2+": "cadmium(II)", "Hg2+": "mercury(II)", "Sn2+": "tin(II)", "Pb2+": "lead(II)"}

# The classes were fixed after the lists in books, before anything was counted with them.
CLASSES = {"H": "Li K Na Mg Ca Al Ti Cr Mn Fe".split(), "M": "Fe Co Ni Cu Zn Sn Pb".split(), "S": "Cu Ag Cd Hg Au Pd Pt".split()}
CLASS_OF = {"Mg2+": "H", "Ca2+": "H", "Al3+": "H", "Cr3+": "H", "Mn2+": "H", "Fe3+": "H", "Fe2+": "M", "Co2+": "M", "Ni2+": "M", "Cu2+": "M", "Zn2+": "M",
            "Sn2+": "M", "Pb2+": "M", "Ag+": "S", "Cd2+": "S", "Hg2+": "S"}
CLASS_HUE = {"H": HARD, "M": MIDDLE, "S": SOFT}
ORE = {"Mg": "O", "Ca": "O", "Al": "O", "Cr": "O", "Mn": "O", "Fe": "O", "Co": "O S", "Ni": "O S", "Cu": "S", "Zn": "S", "Ag": "S", "Cd": "S", "Hg": "S",
       "Sn": "O", "Pb": "S", "Au": "0"}

# The polarizability of the single ion in cubic Bohr radii, Alvarado and others 2026.
CLOUD = {"Cr3+": 2.026, "Mn2+": 3.551, "Fe3+": 1.7767, "Co2+": 3.286, "Ni2+": 3.043, "Cu2+": 2.986, "Zn2+": 2.550, "Ag+": 9.8, "Cd2+": 5.330, "Sn2+": 15.43,
         "Pb2+": 13.815, "Hg2+": 7.61}


def _read():
    table, heat, hollow = {k: {} for k in WHICH.values()}, {}, set()
    with open(EXTRACT / "halides.csv", newline="") as f:
        for r in csv.DictReader(f):
            which = WHICH[r["file"]]
            table[which].setdefault(r["metal"], {})[r["halide"]] = round(float(r["log_k1"]), 2)          # as the chapter prints it
            if which == "first":
                if r["heat_kj_per_mol"]:
                    heat[r["metal"], r["halide"]] = float(r["heat_kj_per_mol"])
                if not r["measured_at_strength"] or float(r["measured_at_strength"]) > 0.5:
                    hollow.add((r["metal"], r["halide"]))
    return table, heat, hollow


TABLE, WARM, HOLLOW = _read()
FIRST = TABLE["first"]
STEP = {m: v["Cl"] - v["F"] for m, v in FIRST.items() if "F" in v and "Cl" in v}
ORDER = sorted(STEP, key=STEP.get)


def push(metal, halide):
    """The push -dG and its two shares, -dH and T dS, in kJ/mol at 25 degrees."""
    g, h = -POWER * FIRST[metal][halide], WARM[metal, halide]
    return -g, -h, h - g


def ion(m):
    """The metal ion as mathematics."""
    s = m.rstrip("+0123456789")
    return rf"\mathrm{{{s}^{{{m[len(s):]}}}}}"


def number(v, digits=2):
    """A number as a label, with a minus sign."""
    return f"{round(v, digits) + 0.0:.{digits}f}"


def signed(v, digits=2):
    return ("+" if v > 0 else "") + number(v, digits)


def halides(c, x, y, w, h, lo, hi, step=5, title=True, small=False, four=FOUR, numbers=True):
    """The axis log K1 upwards and the halides to the right. Gives the function from the halide and the value to the page."""
    gap = w / len(four)

    def at(k, v):
        return x + gap * (four.index(k) + 0.5), y + h * (v - lo) / (hi - lo)
    c.segment((x, y), (x, y + h), color="ink", width=0.8)
    c.segment((x, y), (x + w, y), color="ink", width=0.8)
    v = math.ceil(lo / step) * step
    while v <= hi + 1e-9:
        up = at(four[0], v)[1]
        c.segment((x - 0.08, up), (x, up), color="ink", width=0.8)
        if v == 0 and lo < 0:
            c.segment((x, up), (x + w, up), color="light", width=0.8, layer=0)
        if numbers:
            c.label((x - 0.14, up), rf"{v}", pos="left", gap=0, tick=True, size="footnotesize")
        v += step
    for k in four:
        c.text((at(k, lo)[0], y - 0.28), STRUT + k, gap=0, **({"size": "footnotesize", "tick": True} if small else {}))
    if title:
        c.label((x - 0.1, y + h + 0.3), r"\log K_1", pos="right", gap=0)
    return at


def row(c, at, metal, colour="ink", width=1.4, r=0.085, values=None, dash="solid", four=FOUR):
    """One metal on the axis. The mark of an uncertain number is hollow."""
    v = values or FIRST[metal]
    pts = [(k, at(k, v[k])) for k in four if k in v]
    if len(pts) > 1:
        c.path([p for _, p in pts], color=colour, width=width, dash=dash)
    for k, p in pts:
        weak = values is None and (metal, k) in HOLLOW
        c.circle(p, r, n=40, fill="white" if weak else colour, color=colour, width=1.1)
    return dict(pts)


def metals(c, x, y, words, hues, w=0.92, h=0.82, periods=(3, 6), last=14):
    """A piece of the periodic table. words maps symbols to the letters of the square, and hues to its colour."""
    from chb.figlib import elements as el
    seen = 0
    for s in el.SYMBOLS:
        g, p = cell(s)
        if g != int(g) or p != int(p) or not periods[0] <= -p <= periods[1] or g > last:
            continue
        a, b = x + w * (g - 1), y + h * (periods[1] + p)
        have = s in words
        seen += have
        c.polygon([(a, b), (a + w, b), (a + w, b + h), (a, b + h)], color="muted" if have else "light", width=0.6, fill=tint(hues[s], 0.78) if have else "white")
        c.label((a + w / 2, b + h * (0.7 if have else 0.5)), rf"\mathrm{{\smash[b]{{{s}}}}}", pos="center", color="ink" if have else "muted", size="footnotesize", tick=True)
        if have:
            c.text((a + w / 2, b + 0.27 * h), r"\textbf{" + words[s] + "}", gap=0, color=hues[s])
    return seen


def bar(c, x, y, value, scale, colour, letter, h=0.36, digits=1, show=True):
    """A bar of kJ/mol from x to the right (forwards) or to the left (backwards), with its letter and its number."""
    end = x + scale * value
    c.polygon([(x, y - h / 2), (end, y - h / 2), (end, y + h / 2), (x, y + h / 2)], fill=tint(colour, 0.35), color=colour, width=0.8)
    side = "right" if value >= 0 else "left"
    if show:
        c.text((end + (0.1 if value >= 0 else -0.1), y), STRUT + rf"{letter}\ ${number(value, digits)}$", pos=side, gap=0, color=colour)


def panel(c, x0, y0, x1, y1, title="", colour="light"):
    c.rounded_rect(x0, y0, x1, y1, 0.1, color=colour, width=0.9, fill="white", layer=0)
    if title:
        c.text(((x0 + x1) / 2, y1 - 0.32), STRUT + r"\textbf{" + title + "}", gap=0)


def ball(c, p, r, hue, words="", colour="ink"):
    c.circle(p, r, n=48, fill=tint(hue, 0.6), color=hue, width=1.0)
    if words:
        c.label(p, words, pos="center", color=colour, size="footnotesize", tick=True)


def water(c, p, turn=0.0, k=1.0, free=False):
    """A water molecule with its oxygen at p. The two hydrogen atoms look in the direction turn, in degrees."""
    for d in (-52, 52):
        a = math.radians(turn + d)
        c.circle((p[0] + 0.23 * k * math.cos(a), p[1] + 0.23 * k * math.sin(a)), 0.11 * k, n=24, fill="white", color=FREED if free else GREY, width=0.8)
    c.circle(p, 0.19 * k, n=36, fill=tint(FREED if free else OXYGEN, 0.35 if free else 0.55), color=FREED if free else OXYGEN, width=0.9)


def spoon(c, x, y, k=1.0, dark=True):
    """A spoon that stands on its bowl: the middle of the bowl is at (x, y). The bowl and the lowest part of the handle are dark."""
    silver, black = "#DDE3EA", "#3B3F46"
    c.polygon([(x - 0.07 * k, y + 0.8 * k), (x + 0.07 * k, y + 0.8 * k), (x + 0.16 * k, y + 3.0 * k), (x + 0.1 * k, y + 3.2 * k), (x - 0.1 * k, y + 3.2 * k),
               (x - 0.16 * k, y + 3.0 * k)], fill=silver, color=METAL, width=0.9)
    oval = [(x + 0.55 * k * math.cos(a) * (1 - 0.13 * math.sin(a)), y + 0.86 * k * math.sin(a)) for a in (2 * math.pi * j / 72 for j in range(72))]
    c.polygon(oval, fill=black if dark else silver, color=METAL, width=1.0)
    if dark:
        c.polygon([(x - 0.075 * k, y + 0.82 * k), (x + 0.075 * k, y + 0.82 * k), (x + 0.1 * k, y + 1.35 * k), (x - 0.1 * k, y + 1.35 * k)], fill="#6B6F77", color=METAL, width=0.5)
    c.path([(x - 0.28 * k, y + 0.35 * k), (x - 0.33 * k, y), (x - 0.24 * k, y - 0.38 * k)], color="#8B9099" if dark else "white", width=1.6, smooth=True)


def check():
    want = {"Cr3+": -5.09, "Fe3+": -4.56, "Sn2+": -2.85, "Cu2+": -1.60, "Mn2+": -1.50, "Ni2+": -0.99, "Co2+": -0.96, "Zn2+": -0.90, "Pb2+": -0.30, "Cd2+": 0.78,
            "Ag+": 2.91, "Hg2+": 5.73}
    assert ORDER == list(want) and all(abs(STEP[m] - v) < 0.0065 for m, v in want.items())
    assert [round(v, 1) for v in push("Al3+", "F")] == [40.0, -4.6, 44.6]
    assert [round(push("Hg2+", x)[0], 1) for x in FOUR] == [9.0, 41.7, 54.9, 76.5]
    assert [round(push("Hg2+", x)[2], 1) for x in FOUR] == [13.0, 18.7, 12.7, 5.0]
    assert HOLLOW == {("Ca2+", "F"), ("Cr3+", "Cl"), ("Cr3+", "Br"), ("Cr3+", "I"), ("Ni2+", "Cl"), ("Ni2+", "Br"), ("Zn2+", "I"), ("Sn2+", "F"), ("Pb2+", "F")}, HOLLOW
    hard = [m for m in STEP if CLASS_OF[m] == "H"]
    soft = [m for m in STEP if CLASS_OF[m] == "S"]
    assert len(hard) == 3 and all(STEP[m] < 0 for m in hard) and len(soft) == 3 and all(STEP[m] > 0 for m in soft)
    print("Chapter 9 of I2: the numbers of the figures are checked")


__all__ = ["CLASSES", "CLASS_HUE", "CLASS_OF", "CLOUD", "DISC", "FIRST", "FOUR", "FREEDOM", "FREED", "GREY", "HALIDE", "HARD", "HEAT", "HOLLOW", "METAL", "MIDDLE",
           "NAME", "ORDER", "ORE", "OXYGEN", "POWER", "SOFT", "STEP", "STRUT", "SULFUR", "TABLE", "WARM", "ball", "bar", "check", "halides", "ion", "metals",
           "number", "page", "panel", "push", "row", "signed", "spoon", "tint", "water"]

if __name__ == "__main__":
    check()
