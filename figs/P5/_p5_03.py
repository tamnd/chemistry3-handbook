"""Shared by the figures of P5, Chapter 3: the constants of the chapter, a comb, a plot in a box, and three atoms in a row.

The constants of carbon monoxide and hydrogen chloride come from the lines of the JPL catalog (jplco2026, jplcatalog2026), and those
of carbonyl sulfide from the tables of NIST (nisttriatomic). Run the file by itself: it compares them with the numbers of the text.
"""

import math

from _p5 import GREY, JUMP, LOST, RIGHT, SHAKE, STRUT, TURN, WRONG, atom, page, says, tint
from _p5_numbers import crowd, heat, turning_lines

from chb.figlib import FULL, MARK, figure
from chb.figlib.physics import Frame

W = 2.54 * FULL                                                     # the width of the page in centimetres
MHZ = 29979.2458                                                    # MHz for one wave in a centimetre
CO_B, CO_D = 57635.968 / MHZ, 0.18349 / MHZ
HCL_B, HCL_D = 10.4400, 5.240e-4
HCL_PLACES = (20.878, 41.744, 62.584, 83.387, 104.138, 124.827, 145.440, 165.965, 186.390, 206.702, 226.889, 246.939)
FACTOR = 5.053790084e9                                              # h over 8 pi squared, in u pm squared MHz
MASS = {"O": 15.99491462, "C": 12.0, "S": 31.9720711744, "34S": 33.967867004, "33S": 32.9714589098, "13C": 13.00335483507, "18O": 17.99915961286}
OCS = {("O", "C", "S"): 6081.492475, ("O", "C", "34S"): 5932.8379, ("O", "13C", "S"): 6061.92510, ("O", "C", "33S"): 6004.922, ("18O", "C", "S"): 5704.8607}
COMMON = ("O", "C", "S")
Z_O, Z_C, Z_S = 168.42, 52.14, 103.83                                # pm from the middle of mass, from the exchange of the sulfur


def say(c, x, y, words, pos="right", color="ink", size="small", gap=0):
    """Words on the page that do not jump up or down with their letters."""
    c.text((x, y), words if words.startswith("$") else STRUT + words, pos=pos, color=color, size=size, gap=gap)


def pair_curve(row, oc):
    """The C-S length that belongs to the O-C length oc for one kind of OCS, both in pm, from its moment of inertia."""
    o, m, s = (MASS[k] for k in row)
    a, b = (m + o) * s, 2 * o * s * oc
    k = (o * m + o * s) * oc * oc - FACTOR / OCS[row] * (o + m + s)
    return (-b + math.sqrt(b * b - 4 * a * k)) / (2 * a)


def comb(c, f, lines, colour=TURN, width=1.5, dash="solid"):
    """The teeth of a comb in the frame f. lines is a list of (place, height)."""
    for x, h in lines:
        c.segment(f(x, 0), f(x, h), color=colour, width=width, dash=dash)


def base(c, f, name, ticks, y=0.0, numbers=True, over=0.3):
    """Only the lower axis of a frame, with its ticks and with its name at the right end below it."""
    (x0, x1), low = f.xr, f.yr[0] + y
    c.arrow(f(x0, low), f(x1, low) + (over, 0), width=0.8)
    for t in ticks:
        c.tick(f(t, low), (0, 1))
        if numbers:
            say(c, *(f(t, low) - (0, 0.24)), f"{t:g}", pos="center", size="footnotesize")
    if name:
        say(c, f(x1, low)[0] + over, f(x1, low)[1] - 0.62, name, pos="left", color="mutedtext")


def check():
    assert abs(math.sqrt(168576 / (6.856209 * CO_B)) - 113.09) < 0.01 and abs(pair_curve(COMMON, 116.289) - pair_curve(("O", "C", "34S"), 116.289)) < 1e-4
    top = {T: max(enumerate(crowd(CO_B, T, CO_D)), key=lambda t: t[1])[0] for T in (20, 100, 298)}
    line = {T: max(turning_lines(CO_B, T, CO_D), key=lambda t: t[2])[0] for T in (20, 40, 100, 150, 298)}
    assert top == {20: 1, 100: 4, 298: 7} and line == {20: 2, 40: 4, 100: 6, 150: 8, 298: 12}, (top, line)


if __name__ == "__main__":
    check()

__all__ = ["CO_B", "CO_D", "COMMON", "FULL", "Frame", "GREY", "HCL_B", "HCL_D", "HCL_PLACES", "JUMP", "LOST", "MARK", "MASS", "OCS", "RIGHT", "SHAKE", "TURN",
           "W", "WRONG", "Z_C", "Z_O", "Z_S", "atom", "base", "comb", "crowd", "figure", "heat", "math", "page", "pair_curve", "say", "says", "tint", "turning_lines"]
