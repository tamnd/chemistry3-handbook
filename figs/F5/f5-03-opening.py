"""F5, Chapter 3, the opening: seven lines of a file, the measurement in three views, and the way from light to a text."""

import math

from _f5_03 import CHOSEN, FINE, LOST, PAPER, RAW, STRUT, card, code, page, row, text_of, tint, tt

from chb.figlib import FILL, FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

FILE = text_of("data", "F5", "frere-raw", "raw", "vo201.csv")


@figure("f5-03-opening-two-points", size=(FULL, 2.05), kind="drawing",
        alt="Seven lines of a file, from line 137 to line 143. Each has a time, a semicolon and a reading. Line 142 is marked: 1.091.667;0.1593. Beside it stand the "
            "words: the time has two points, and the reading has one.")
def two_points(c):
    page(c, FULL, 2.05)
    shown = FILE[136:143]
    assert shown[5] == "1.091.667;0.1593" and len(shown) == 7
    p, step, x, top = 0.29, 0.66, 1.55, 4.53
    c.polygon([(0.2, 0.1), (6.75, 0.1), (6.75, 5.0), (0.2, 5.0)], fill=PAPER, color="muted", width=0.8, layer=FILL)
    y5 = top - 5 * step
    c.polygon([(0.2, y5 - 0.3), (6.75, y5 - 0.3), (6.75, y5 + 0.3), (0.2, y5 + 0.3)], fill=tint(LOST, 0.72), color=None, layer=FILL)
    for k, words in enumerate(shown):
        c.text((0.85, top - k * step), str(137 + k), size=FINE, color=RAW)
        row(c, x, top - k * step, words, size="large", pitch=p)
    for k in (1, 5):
        c.circle((x + (k + 0.5) * p, y5 - 0.1), 0.17, n=36, color=LOST, width=1.4)
    c.arrow((7.75, y5), (6.95, y5), color=LOST, width=1.6)
    c.text((7.9, y5), STRUT + "What time is this?", pos="right", gap=0, color=LOST)
    c.text((7.9, y5 + 0.5), STRUT + "One number, two points.", pos="right", gap=0)
    c.text((7.9, 4.53), STRUT + "in front of the semicolon: a time in min", pos="right", gap=0, size=FINE)
    c.text((7.9, 4.05), STRUT + "behind it: a reading of the instrument", pos="right", gap=0, size=FINE)
    c.text((7.9, 3.21), STRUT + "The times below 1 min are all in order.", pos="right", gap=0, size=FINE)
    c.text((7.9, 0.57), STRUT + "13 of the 133 times look like this.", pos="right", gap=0, size=FINE)


def bond(c, p, q, twice=False):
    if not twice:
        c.segment(p, q, color="ink", width=1.6)
        return
    a = math.atan2(q[1] - p[1], q[0] - p[0]) + math.pi / 2
    for s in (-0.13, 0.13):
        d = (s * math.cos(a), s * math.sin(a))
        c.segment((p[0] + d[0], p[1] + d[1]), (q[0] + d[0], q[1] + d[1]), color="ink", width=1.2)


@figure("f5-03-three-views-file", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of one measurement. What you see: a cell in a beam of light, with a yellow solution at the start and a red one at the end. What the particles do: the ring of "
            "four atoms in the dye, three carbon atoms and one nitrogen atom, opens between nitrogen and carbon. What the symbols say: four lines of the file, with a time, a semicolon and a reading.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    for x, colour, words in ((2.7, "#F2D13C", "at first"), (7.3, "#D7463B", "later")):
        see.polygon([(x - 1.0, 2.4), (x + 1.0, 2.4), (x + 1.0, 6.6), (x - 1.0, 6.6)], fill=colour, color=None, layer=FILL)
        see.path([(x - 1.0, 7.5), (x - 1.0, 2.4), (x + 1.0, 2.4), (x + 1.0, 7.5)], color="ink", width=1.3)
        see.arrow((x - 2.1, 4.6), (x - 1.1, 4.6), color=RAW, width=2.6)
        see.arrow((x + 1.1, 4.6), (x + 1.9, 4.6), color=RAW, width=1.0)
        see.text((x, 1.75), STRUT + words, size=FINE)
    see.text((5, 0.7), STRUT + "yellow turns to red", size=FINE)
    r = 0.55
    for x, opened in ((2.6, False), (7.2, True)):
        n, c1, c2, c3 = (x - 0.85, 3.7), (x + 0.85, 3.7), (x + 0.85, 5.4), (x - 0.85, 5.4)
        if opened:
            c1 = (x + 1.35, 3.35)
        o = (c1[0] + 0.55, c1[1] - 1.35)
        bond(do, n, c3)
        bond(do, c3, c2)
        bond(do, c2, c1)
        bond(do, c1, o, twice=True)
        if not opened:
            bond(do, n, c1)
        for p, q in ((n, (n[0] - 0.75, n[1] - 0.75)), (c2, (c2[0] + 0.7, c2[1] + 0.75)), (c3, (c3[0] - 0.7, c3[1] + 0.75))):
            do.segment(p, q, color="muted", width=1.2, dash="dotted")
        for p, s in ((n, "N"), (c1, "C"), (c2, "C"), (c3, "C"), (o, "O")):
            el.atom(do, p, s, r=r, size=FINE)
        if opened:
            do.segment((n[0] + 0.62, n[1] - 0.05), (c1[0] - 0.62, c1[1] + 0.05), color=LOST, width=1.4, dash="dashed")
    do.arrow((4.35, 4.6), (5.45, 4.6), color="ink", width=1.3)
    do.text((5, 7.35), STRUT + "one ring of the dye", size=FINE)
    do.text((5, 0.7), STRUT + "the ring opens here", size=FINE, color=LOST)
    code(symbols, 0.75, 7.4, [""] * 5, 8.5, step=1.1)
    for k, words in enumerate([*FILE[10:13], "...", FILE[136]]):
        row(symbols, 1.25, 7.4 - 0.12 - 1.1 * (k + 0.5), words, pitch=0.45)
    symbols.text((5, 0.7), STRUT + "time; reading", size=FINE)


@figure("f5-03-from-light-to-text", size=(FULL, 1.95), kind="drawing",
        alt="Six boxes in a row with arrows between them: light, a voltage of 2.079 V, a count of 41580, an absorbance of 0.15927, the characters 0.1593, and a file. Under the arrows stands what happens: "
            "noise comes in; rounded to a whole number; divided by a second count, then a logarithm; rounded to four places; saved, perhaps by another program.")
def light_to_text(c):
    page(c, FULL, 1.95)
    assert abs(math.log10(60000 / 41580) - 0.15927) < 5e-6
    w, gap, y0, y1 = 1.62, 0.7, 2.3, 3.9
    shown = (("light", None), ("a voltage", "2.079 V"), ("a count", "41580"), ("absorbance", "0.15927"), ("characters", None), ("a file", None))
    what = (("noise", "comes in"), ("rounded to a", "whole number"), ("divided, then", "a logarithm"), ("rounded to", "four places"), ("saved, perhaps", "by a program", "that helps"))
    for k, (name, value) in enumerate(shown):
        x = 0.12 + k * (w + gap)
        card(c, x, y0, x + w, y1, color=CHOSEN if k == 5 else "muted", width=1.6 if k == 5 else 0.9)
        c.text((x + w / 2, y1 + 0.35), STRUT + name)
        m = x + w / 2
        if value:
            c.text((m, (y0 + y1) / 2), STRUT + value)
        elif k == 0:
            for a in range(0, 360, 45):
                u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
                c.segment((m + 0.34 * u, 3.1 + 0.34 * v), (m + 0.58 * u, 3.1 + 0.58 * v), color="#B45309", width=1.3)
            c.circle((m, 3.1), 0.24, n=40, fill="#F2D13C", color="ink", width=0.8)
        elif k == 4:
            for j, ch_ in enumerate("0.1593"):
                a = x + 0.12 + 0.23 * j
                c.polygon([(a, 2.85), (a + 0.23, 2.85), (a + 0.23, 3.35), (a, 3.35)], fill="white", color="ink", width=0.6)
                c.text((a + 0.115, 3.1), tt(ch_))
        else:
            for j in range(5):
                c.segment((x + 0.25, 3.6 - 0.25 * j), (x + 0.7, 3.6 - 0.25 * j), color=RAW, width=1.6)
                c.segment((x + 0.9, 3.6 - 0.25 * j), (x + 1.35, 3.6 - 0.25 * j), color=RAW, width=1.6)
                c.text((x + 0.8, 3.6 - 0.25 * j), tt(";"), size=FINE)
        if k < 5:
            c.arrow((x + w + 0.08, 3.1), (x + w + gap - 0.08, 3.1), color=LOST, width=1.8)
            for j, words in enumerate(what[k]):
                c.text((x + w + gap / 2, 1.75 - 0.42 * j), STRUT + words, size=FINE, color=LOST)
    c.text((6.73, 0.2), STRUT + "The reading of line 142. The voltage and the counts are invented so that they fit it.", size=FINE, color=RAW)
