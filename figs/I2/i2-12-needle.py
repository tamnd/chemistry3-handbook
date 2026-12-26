"""I2, Chapter 12, Section 1: fig:exg-one-then-two, fig:exg-needle, fig:exg-half-way, fig:exg-check-half-life."""

import math

from _i2 import STRUT, page
from _i2_10 import Frame
from _i2_12 import END, NEEDLE, left
from _i2_12_draw import AMMONIA, BROMIDE, WATER_HUE, dot, flat, panel

from chb.figlib import FULL, figure

BLUE = "#1D4ED8"


@figure("i2-12-one-bromide-then-two", size=(FULL, 2.15), aspect="auto", kind="particles",
        alt="Three states in a row. First cobalt with four ammonia and two bromides, charge 1+, and one free bromide: 2 ions. Then one bromide has "
            "been replaced by water, charge 2+, 3 ions. Then both, charge 3+, 4 ions.")
def steps(c):
    page(c, FULL, 2.15)
    for k, (br, charge) in enumerate(((2, "+"), (1, "2+"), (0, "3+"))):
        x0 = 0.15 + 4.6 * k
        panel(c, x0, 0.85, x0 + 3.95, 4.75)
        x, y = x0 + 1.45, 2.8
        taken = [AMMONIA] * 6
        for seat_, which in ((1, 0), (4, 1)):
            taken[seat_] = BROMIDE if which < br else WATER_HUE
        flat(c, x, y, 1.1, taken, word="Co")
        c.label((x + 1.1, y + 1.35), rf"\mathbf{{{charge}}}", pos="center", gap=0)
        for j in range(3 - br):
            dot(c, (x0 + 3.35, y - 0.6 + 0.62 * j), BROMIDE, 0.21)
        c.text((x0 + 2.0, 0.45), STRUT + f"{4 - br} ions for each cobalt", gap=0)
        if k:
            c.arrow((x0 - 0.58, y), (x0 - 0.08, y), color="ink", width=1.6)
    for k, (word, hue) in enumerate((("ammonia", AMMONIA), ("bromide", BROMIDE), ("water", WATER_HUE))):
        dot(c, (3.8 + 2.4 * k, 5.12), hue, 0.12)
        c.text((4.05 + 2.4 * k, 5.12), STRUT + word, pos="right", gap=0, color=hue)


@figure("i2-12-needle-with-time", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Six points of the needle against the minutes: 190.6 at 0, 288.0 at 5, 325.5 at 10, 340.7 at 15, 347.8 at 20 and 363.5 at 40. A line at "
            "379.6 is the end, and a dashed line at 285.1 the half of the way. The points cross it a little before 5 minutes.")
def needle(c):
    page(c, FULL, 2.85)
    f = Frame(c, 1.3, 1.25, 11.6, 6.5, (0, 42), (150, 400))
    f.axes((0, 5, 10, 15, 20, 30, 40), (150, 200, 250, 300, 350, 400), "minutes after the first reading", r"$\mu$ in 500 litres")
    half = (NEEDLE[0][1] + END) / 2
    assert abs(half - 285.1) < 0.01
    c.segment((f.left, f.y(END)), (f.right, f.y(END)), color="#BE123C", width=1.2)
    c.segment((f.left, f.y(half)), (f.right, f.y(half)), color="#64748B", width=1.1, dash="dashed")
    c.text((f.right + 0.12, f.y(END)), STRUT + f"end {END:.1f}", pos="right", gap=0, color="#BE123C")
    c.text((f.right + 0.12, f.y(half)), STRUT + "half way", pos="right", gap=0, color="mutedtext")
    c.path([f.at(t, v) for t, v in NEEDLE], color=BLUE, width=1.3)
    f.dots(NEEDLE, r=0.1, fill=BLUE, color=BLUE)
    for t, v in NEEDLE:
        c.label((f.x(t) + 0.2, f.y(v) - 0.27), f"{v:.1f}", pos="right", gap=0, size="footnotesize", tick=True, color=BLUE, halo=True)


@figure("i2-12-half-way-in-five-minutes", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="The part of the way still to go on a scale of powers, from 1 down to 0.05. The points 1, 0.485, 0.286, 0.206, 0.168 and 0.085 bend away "
            "from the straight dashed line of one single step, which is at 0.06 after 20 minutes.")
def half_way(c):
    page(c, FULL, 2.75)
    lo = math.log10(0.05)
    f = Frame(c, 1.5, 1.25, 11.8, 6.3, (0, 42), (lo, 0))
    ys = (1, 0.5, 0.25, 0.125, 0.0625)
    f.axes((0, 5, 10, 15, 20, 30, 40), [math.log10(v) for v in ys], "minutes after the first reading", "part still to go",
           yl=["1", "1/2", "1/4", "1/8", "1/16"])
    k = -math.log(left(NEEDLE[1][1])) / 5
    assert abs(k - 0.145) < 0.001
    stop = -math.log(0.05) / k
    c.segment(f.at(0, 0), f.at(stop, lo), color="#64748B", width=1.2, dash="dashed")
    c.text((f.x(13.6), f.y(-0.99)), STRUT + "one step", pos="left", gap=0, color="mutedtext", halo=True)
    pts = [(t, math.log10(left(v))) for t, v in NEEDLE]
    c.path([f.at(*p) for p in pts], color=BLUE, width=1.3)
    f.dots(pts, r=0.1, fill=BLUE, color=BLUE)
    for (t, v), words in zip(pts, ("1", "0.485", "0.286", "0.206", "0.168", "0.085")):
        assert abs(10**v - float(words)) < 0.0006
        if t:
            c.label((f.x(t) + 0.12, f.y(v) + 0.27), words, pos="right", gap=0, size="footnotesize", tick=True, color=BLUE, halo=True)


def slow_start(t):
    """Two steps in a row with the same constant: what is not yet at the end."""
    k = 0.13
    return (1 + k * t) * math.exp(-k * t)


def two_kinds(t):
    """Half of the way in 5 minutes, a quarter left after 25."""
    a, b, s = 0.45, 0.0275, 0.4982
    return (1 - s) * math.exp(-a * t) + s * math.exp(-b * t)


@figure("i2-12-check-half-life", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three small graphs of the part left against the minutes from 0 to 40. K falls to one half at 10, one quarter at 20, one eighth at 30. L "
            "falls to one half at 5 and to one quarter only at 25. M stays high at first, and then falls.")
def check(c):
    page(c, FULL, 2.4)
    laws = (("K", lambda t: 0.5 ** (t / 10)), ("L", two_kinds), ("M", slow_start))
    assert abs(two_kinds(5) - 0.5) < 0.02 and abs(two_kinds(25) - 0.25) < 0.01 and slow_start(2) > 0.95
    for k, (word, law) in enumerate(laws):
        x0 = 1.0 + 4.35 * k
        f = Frame(c, x0, 1.2, x0 + 3.5, 5.3, (0, 40), (0, 1))
        for v in (0.25, 0.5, 0.75, 1):
            c.segment((f.left, f.y(v)), (f.right, f.y(v)), color="light", width=0.6)
        for t in (10, 20, 30, 40):
            c.segment((f.x(t), f.low), (f.x(t), f.high), color="light", width=0.6)
        f.axes((0, 10, 20, 30, 40), (0, 0.5, 1), "minutes", "", grid=False)
        f.curve(law, color=BLUE, width=1.9)
        c.text((x0 + 2.9, 4.75), STRUT + rf"\textbf{{{word}}}", gap=0, halo=True)
    c.text((0.3, 5.75), STRUT + "part left", pos="right", gap=0)
