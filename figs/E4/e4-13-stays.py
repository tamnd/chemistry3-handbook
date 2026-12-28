"""E4, Chapter 13, Section 13.4: the weak young Sun, the brake after a push, the times when it slipped, oxygen on the same wheel, and the check on signs."""

# names
from _e4_lng import (AIR, AIR_AND_SEA, BACK, BIO, BLUE, CALC, CLAY, COAL, FILL, FULL, GIVE, GREY, LINE, MAIN, MARK, MELT, METAL, OLIV, PLAG, RIGHT, STORE, W, WRONG, arrow, card, curve, figure,
                     mark, page, panel, plot, push, rect, says, tint, tree, volcano, words)
# end

import math

SIGMA, SUN, ALBEDO = 5.670374419e-8, 1361.0, 0.294


def shines(ago):
    """The brightness of the Sun over that of today, ago in billion years, by the formula in feulner2012."""
    return 1 / (1 + 0.4 * ago / 4.57)


def ground(ago):
    """Degrees Celsius of the ground if the air keeps the 33 degrees of today."""
    return (SUN * shines(ago) * (1 - ALBEDO) / 4 / SIGMA) ** 0.25 + 33.0 - 273.15


assert [round(shines(a), 3) for a in (3.5, 2.5)] == [0.765, 0.82] and round(ground(0)) == 15 and round(ground(3.5)) == -2 and round(ground(2.5)) == 3
FREEZE = next(a / 100 for a in range(457) if ground(a / 100) < 0)
assert round(FREEZE, 1) == 3.1


@figure("e4-13-a-weak-young-sun", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The computed temperature of the ground with the air of today, against the time before today. It is 15 degrees now and falls below zero 3.1 billion years ago. A bar shows that the rocks tell of liquid water back to 3.5 billion years, and perhaps 3.8.")
def sun(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.4, 1.95, 9.2, 6.2), (4.5, 0), (-10, 20), (4, 3, 2, 1, 0), (-10, 0, 10, 20), "billion years before today", "temperature of the ground in degrees Celsius", ytick=lambda v: f"${v}$")
    a, b = at(4.5, -10), at(FREEZE, 0)
    rect(c, a[0], a[1], b[0], b[1], colour=None, width=0, fill=tint(BLUE, 0.86), layer=BACK)
    c.segment(at(4.5, 0), at(0, 0), color=BLUE, width=1.2, dash="dashed")
    words(c, *[p + d for p, d in zip(at(0.9, 0), (0, -0.28))], "water freezes", colour="mutedtext")
    curve(c, at, ground, 4.5, 0, colour=WRONG, width=2.2)
    for u in (3.5, 2.5, 0):
        mark(c, *at(u, ground(u)), colour=WRONG)
    x0, x1, x2 = at(3.8, 0)[0], at(3.5, 0)[0], at(0, 0)[0]
    y = at(0, 17.4)[1]
    rect(c, x1, y - 0.24, x2, y + 0.24, colour=CALC, width=1.0, fill=tint(CALC, 0.6), layer=MAIN)
    rect(c, x0, y - 0.24, x1, y + 0.24, colour=CALC, width=1.0, fill=tint(CALC, 0.9), layer=MAIN, dash="dashed")
    words(c, (x1 + x2) / 2, y, "liquid water, from the rocks", gap=0)
    for y, ago, r in ((5.35, 0, 0.62), (3.0, 3.5, 0.62)):
        c.circle((10.45, y), r, fill=tint(MELT, 0.35 + 0.9 * (1 - shines(ago))), color=MELT, width=1.2, layer=MAIN)
    words(c, 11.25, 5.35, ["Sun today", r"100\%"], pos="right")
    words(c, 11.25, 3.0, ["3.5 billion", "years ago", r"77\%"], pos="right")
    says(c, W - 0.2, 0.33, "computed: today's air under a weaker Sun")


@figure("e4-13-brake-after-a-push", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The part of a push of 5 percent that is left, against the time in thousand years up to one million. Without a brake all of it stays. With a brake of strength 1 there are 15 percent left at the end, with strength 2 there are 2 percent, with strength 5 it is down to 37 percent after 100 thousand years and gone after 500 thousand.")
def brake(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.4, 1.6, 10.2, 5.9), (0, 1000), (0, 100), (0, 200, 400, 600, 800, 1000), (0, 50, 100), "thousand years after the push", "part of the push that is left, percent", grid=True)
    left = lambda n: lambda t: 100 * (push(1.05, n, 1000 * t, 400) - 1) / 0.05  # noqa: E731
    for n, colour, word, y in ((0, GREY, "no brake", 100), (1, PLAG, "strength 1", 15.2), (2, CALC, "strength 2", 2.2), (5, WRONG, "strength 5", None)):
        curve(c, at, left(n), 0, 1000, colour=colour, width=2.4 if n == 5 else 1.6, n=80)
        if n in (0, 1):
            words(c, 10.35, at(0, y)[1], word, pos="right", gap=0)
    words(c, 10.35, at(0, 4.5)[1], "strength 2", pos="right", gap=0)
    words(c, *at(425, 10.5), "strength 5", colour=WRONG, gap=0)
    p = at(100, left(5)(100))
    mark(c, *p, colour=WRONG)
    c.segment((p[0] + 0.12, p[1] + 0.02), (p[0] + 1.35, p[1] + 1.75), color=GREY, width=0.8)
    words(c, p[0] + 1.45, p[1] + 1.9, r"37\% after 100 thousand years", pos="right", gap=0)
    assert round(left(5)(100)) == 37 and round(left(1)(1000)) == 15 and round(left(2)(1000)) == 2
    says(c, W - 0.2, 0.33, "model with one store")


TIMES = [("people burn coal, oil and gas", 175, 175, WRONG), ("the brake, own time", 8e4, 1.05e5, CALC), ("hot time 56 million years ago", 2e5, 2e5, MELT), ("out of a frozen Earth again", 4e6, 3e7, PLAG),
         ("first ice, 717 to 660", 5.7e7, 5.7e7, BLUE), ("second ice, 650 to 635", 1.5e7, 1.5e7, BLUE)]


@figure("e4-13-when-the-brake-slips", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Above, a line of the last 800 million years with two long ice ages between 717 and 635 million years ago and a hot time 56 million years ago. Below, how long things last, in powers of ten: people have burnt coal for 175 years, the brake needs about 100 thousand years, the hot time lasted 200 thousand, the way out of the ice 4 to 30 million, the two ice ages 57 and 15 million years.")
def slips(c):
    page(c, FULL, 3.4)
    x0, x1, y = 0.7, W - 0.7, 7.05
    px = lambda v: x1 - (x1 - x0) * v / 800  # noqa: E731
    rect(c, x0, y, x1, y + 0.55, colour=LINE, width=1.0, fill=tint(OLIV, 0.75), layer=FILL)
    for a, b in ((717, 660), (650, 635)):
        rect(c, px(a), y, px(b), y + 0.55, colour=BLUE, width=0.8, fill=tint(BLUE, 0.55), layer=MAIN)
    rect(c, px(56) - 0.04, y, px(56) + 0.04, y + 0.55, colour=WRONG, width=0.8, fill=WRONG, layer=MAIN)
    words(c, px(676), y + 0.92, "ice nearly everywhere")
    words(c, px(70), y + 0.92, "hot time")
    for v in range(0, 801, 200):
        c.segment((px(v), y - 0.1), (px(v), y), width=0.8)
        words(c, px(v), y - 0.35, str(v) if v else "today")
    words(c, px(500), y - 0.35, "million years", colour="mutedtext")
    b0, b1, lo, hi = 5.6, W - 0.6, 1.3, 5.6
    qx = lambda v: b0 + (b1 - b0) * (math.log10(v) - 2) / 6  # noqa: E731
    for p, w in ((2, "100"), (3, "1000"), (4, "10,000"), (5, "100,000"), (6, "1 million"), (8, "100 million")):
        c.segment((qx(10**p), lo), (qx(10**p), hi), color="light", width=0.8, layer=BACK)
        words(c, qx(10**p), lo - 0.32, w)
    c.segment((qx(1e7), lo), (qx(1e7), hi), color="light", width=0.8, layer=BACK)
    words(c, b0 + 1.5, lo - 0.75, "years, in powers of ten", colour="mutedtext")
    h = (hi - lo) / len(TIMES)
    for k, (name, a, b, colour) in enumerate(TIMES):
        yy = hi - (k + 0.5) * h
        words(c, b0 - 0.2, yy, name, pos="left", gap=0)
        rect(c, b0, yy - 0.16, qx(a), yy + 0.16, colour=None, width=0, fill=tint(colour, 0.35), layer=MAIN)
        if b > a:
            rect(c, qx(a), yy - 0.16, qx(b), yy + 0.16, colour=colour, width=0.8, fill=tint(colour, 0.75), layer=MAIN)
    says(c, W - 0.2, 0.3, "computed from the dates")


O2_MASS = 31.998 / 12.011
MADE = STORE["kerogen"] * O2_MASS / 1e6                # million Gt of oxygen that came with the black mud
IN_AIR = 1.19
assert round(MADE) == 40 and round(MADE / IN_AIR) == 34


@figure("e4-13-oxygen-on-the-same-wheel", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A leaf splits carbon dioxide and water into sugar and oxygen. A fire or a mouth takes the oxygen back. If the dead leaf is buried in mud, its oxygen stays behind. On the right two squares to scale: 40 million billion tonnes of oxygen came with the black mud of all times, and the air holds 1.2, that is 34 times less.")
def oxygen(c):
    page(c, FULL, 3.0)
    rect(c, 0.3, 0.75, 8.0, 2.0, colour=None, width=0, fill=tint(CLAY, 0.6), layer=BACK)
    rect(c, 0.3, 0.95, 8.0, 1.45, colour=None, width=0, fill=tint(COAL, 0.35), layer=FILL)
    words(c, 4.15, 1.2, "black mud, buried", colour="#ffffff", gap=0)
    tree(c, 1.7, 2.0, 2.4)
    card(c, 3.1, 5.4, 8.0, 6.4, [r"$\mathrm{O_2}$ in the air"], colour=BLUE)
    arrow(c, 2.35, 4.35, 3.35, 5.3, colour=BLUE)
    words(c, 0.4, 5.0, ["a leaf", "gives it"], pos="right", gap=0)
    arrow(c, 6.9, 5.3, 6.9, 3.95, colour=WRONG)
    card(c, 5.0, 2.55, 8.0, 3.85, ["eaten, rotten", "or burnt: all of", "it is used again"], colour=WRONG, line=0.4)
    arrow(c, 2.35, 3.2, 4.9, 3.2, colour=GREY)
    words(c, 3.7, 3.48, "nearly all", gap=0)
    arrow(c, 2.35, 2.75, 3.7, 1.6, colour=COAL)
    words(c, 3.75, 2.25, "a little", gap=0)
    a = 3.0
    x0, y0 = 8.9, 1.55
    rect(c, x0, y0, x0 + a, y0 + a, colour=BLUE, width=1.2, fill=tint(BLUE, 0.75), layer=MAIN)
    s = a * math.sqrt(IN_AIR / MADE)
    rect(c, x0 + a + 0.25, y0, x0 + a + 0.25 + s, y0 + s, colour=BLUE, width=1.2, fill=tint(BLUE, 0.35), layer=MAIN)
    words(c, x0 + a / 2, y0 + a / 2, ["came with", "the black mud", "of all times"])
    words(c, x0 + a + 0.25 + s / 2, y0 + s + 0.55, ["in the", "air"])
    words(c, x0 + a / 2 + 0.4, y0 + a + 0.42, "34 to 1, by area")
    says(c, W - 0.2, 0.33, "computed from the stores")


@figure("e4-13-check-sign-of-an-arrow", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A ring of four cards: carbon dioxide in the air, warmth, rain and weathering, carbon that goes into stone. Four arrows join them, each with a question mark for more or less.")
def signs(c):
    page(c, FULL, 2.6)
    H = 2.54 * 2.6
    xl, xr, yu, yd, w, h = 2.8, 10.5, H - 1.15, 1.55, 1.9, 0.55
    for x, y, t, colour in ((xl, yu, [r"$\mathrm{CO_2}$ in the air"], AIR), (xr, yu, ["warmth"], WRONG), (xr, yd, ["rain and", "weathering"], BLUE), (xl, yd, ["carbon that", "goes into stone"], CALC)):
        card(c, x - w, y - h, x + w, y + h, t, colour=colour)
    ends = [((xl + w + 0.1, yu), (xr - w - 0.1, yu)), ((xr, yu - h - 0.1), (xr, yd + h + 0.1)), ((xr - w - 0.1, yd), (xl + w + 0.1, yd)), ((xl, yd + h + 0.1), (xl, yu - h - 0.1))]
    for k, (a, b) in enumerate(ends):
        arrow(c, *a, *b, colour=GREY, width=2.0)
        x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = ((0, 0.5), (0.6, 0), (0, 0.5), (-0.6, 0))[k]
        c.circle((x + dx, y + dy), 0.3, fill="#ffffff", color=LINE, width=1.2, layer=MARK)
        words(c, x + dx, y + dy, "?", gap=0)
        words(c, x + dx + (0.55 if k in (0, 2) else 0.55 * (1 if k == 1 else -1)), y + dy, "1234"[k], gap=0, colour="mutedtext")
