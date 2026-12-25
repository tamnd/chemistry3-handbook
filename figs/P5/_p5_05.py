"""Shared by the figures of P5, Chapter 5: the constants of hydrogen chloride from its 38 lines, the two branches and their
colours, a ladder of turning levels, an arrow for a line, an axis, and a band on it.

The places are the measured ones of data/P5/hcl-band-1960 (plyler1960), and the constants come from them by least squares.
Run the file by itself: it compares them with the numbers of the text.
"""

import math

from _p5 import GREY, JUMP, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, cross, molecule, page, says, tint
from _p5_band import curve, line, merged, name, seen, teeth
from _p5_numbers import HCL_P, HCL_R, MASS, PAIRS, band, crowd, from_lines, heat, length

from chb.figlib import FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                                     # the width of the page in centimetres
R_COLOUR, P_COLOUR = "#1D4ED8", "#9A3412"                            # the R branch is solid, the P branch is dashed
MARKED = "#BE123C"
STATE0, STATE1 = "#374151", SHAKE                                    # the ladders of v = 0 and of v = 1
LIGHT, HEAVY = from_lines(0), from_lines(1)                          # middle, B0, B1, D, the largest rest
MR = {twin: MASS["H"] * MASS[a] / (MASS["H"] + MASS[a]) for twin, a in ((0, "Cl35"), (1, "Cl37"))}
SHARE37 = 0.2424 / 0.7576                                            # chlorine 37 for each chlorine 35 (nistisotopes2015)


def measured_places(twin=0):
    """(letter, J) and the measured place of each line of one kind of hydrogen chloride."""
    return {("R", j): p[twin] for j, p in enumerate(HCL_R)} | {("P", j): p[twin] for j, p in enumerate(HCL_P, start=1)}


def hcl(T=298, twin=0, top=None):
    """The calculated band of hydrogen chloride at the temperature T."""
    k = LIGHT if twin == 0 else HEAVY
    return band(k[0], k[1], k[2], T, k[3], top)


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def base(c, f, name, ticks, numbers=True, over=0.3, drop=0.24, below=0.62):
    """The lower axis of a frame with ticks. Its name stands at the right end below it."""
    (x0, x1), low = f.xr, f.yr[0]
    c.arrow(f(x0, low), f(x1, low) + (over, 0), width=0.8)
    for t in ticks:
        c.tick(f(t, low), (0, 1))
        if numbers:
            say(c, *(f(t, low) - (0, drop)), f"{t:g}".replace("-", "−"), pos="center", size="footnotesize")
    if name:
        say(c, f(x1, low)[0] + over, f(x1, low)[1] - below, name, pos="left", color="mutedtext")


def side(c, f, name, ticks, over=0.25, digits="g"):
    """The left axis of a frame with ticks. Its name stands above it."""
    x0, (y0, y1) = f.xr[0], f.yr
    c.arrow(f(x0, y0), f(x0, y1) + (0, over), width=0.8)
    for t in ticks:
        c.tick(f(x0, t), (1, 0))
        say(c, *(f(x0, t) - (0.12, 0)), format(t, digits).replace("-", "−"), pos="left", size="footnotesize")
    if name:
        say(c, f(x0, y1)[0] - 0.1, f(x0, y1)[1] + over + 0.25, name, color="mutedtext")


def ladder(c, x0, x1, y0, k, js, colour=STATE0, names="right", width=1.4, size="small", gone=()):
    """The turning levels J of js from x0 to x1, at the heights y0 + k J(J + 1). Gives a function from J to its height.
    The levels of `gone` do not exist: they are dotted."""
    def y(j):
        return y0 + k * j * (j + 1)
    for j in js:
        c.segment((x0, y(j)), (x1, y(j)), color="light" if j in gone else colour, width=width, dash="dotted" if j in gone else "solid")
        if names:
            up = max(0.0, 0.34 - 2 * k) / 2 * {0: -1, 1: 1}.get(j, 0)            # the two lowest names keep a distance
            say(c, x1 + 0.1 if names == "right" else x0 - 0.1, y(j) + up, f"$J = {j}$", pos=names, size=size, color="mutedtext" if j in gone else "ink")
    return y


def jump(c, x, low, high, letter, j=None, width=1.5, pos="center", at=-0.25):
    """The arrow of one line, with its name under its foot (at < 0) or over its head (at > 0)."""
    colour, dash = (R_COLOUR, "solid") if letter == "R" else (P_COLOUR, "dashed")
    c.arrow((x, low), (x, high), color=colour, width=width, dash=dash)
    if j is not None:
        say(c, x, (low if at < 0 else high) + at, f"{letter}({j})", pos=pos, color=colour, size="footnotesize")


def branches(c, lines, to, width=1.5, least=0.004):
    """The teeth of a band, the R branch solid and the P branch dashed, each in its colour."""
    teeth(c, [x for x in lines if x[0] == "R"], to, R_COLOUR, width, least)
    for _, _, p, s in (x for x in lines if x[0] == "P" and x[3] >= least):
        c.segment(to(p, 0), to(p, s), color=P_COLOUR, width=width, dash="densely dashed")


def check():
    for got, want, by in ((LIGHT[0], 2885.98, 0.005), (LIGHT[1], 10.4405, 6e-5), (LIGHT[2], 10.1371, 6e-5), (HEAVY[1], 10.4246, 6e-5), (HEAVY[2], 10.1218, 6e-5)):
        assert abs(got - want) < by, (got, want)
    be = 1.5 * LIGHT[1] - 0.5 * LIGHT[2]
    assert abs(length(MR[0], be) - 127.462) < 0.001 and abs(length(MR[0], LIGHT[1]) - 128.39) < 0.01


if __name__ == "__main__":
    check()

__all__ = ["FULL", "Frame", "GREY", "HCL_P", "HCL_R", "HEAVY", "JUMP", "LIGHT", "LOST", "MARK", "MARKED", "MASS", "MR", "PAIRS", "P_COLOUR", "RIGHT", "R_COLOUR",
           "SHAKE", "SHARE37", "STATE0", "STATE1", "STRUT", "TURN", "W", "WRONG", "band", "base", "branches", "cross", "crowd", "curve", "figure", "hcl", "heat",
           "jump", "ladder", "length", "line", "math", "measured_places", "merged", "molecule", "name", "page", "say", "says", "seen", "side", "teeth", "tint"]
