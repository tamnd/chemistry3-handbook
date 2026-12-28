"""T6, Four ideas from other volumes, fig:t6-one-page. The balance, the film, the rate law, and the rate and the heat."""

import math

from _t6 import A, GREY, LINE, MADE, REAL, TANK, box_line, curve, mol, page, scatter, tint, words

from chb.figlib import BACK, FULL, figure

H = 3.3
W = 6.45
K = 0.0693                                               # a half-life of ten minutes
assert abs(math.exp(-K * 10) - 0.5) < 0.001 and abs(math.exp(-K * 30) - 0.125) < 0.001
TEN = math.exp(80000 / 8.314 * (1 / 350 - 1 / 360))
assert abs(TEN - 2.15) < 0.01


def frame(c, x, y, n, head):
    c.rounded_rect(x, y, x + W, y + 3.95, 0.12, color="light", width=0.9, fill="#ffffff", layer=BACK)
    words(c, x + 0.2, y + 3.65, f"{n}  {head}", pos="right", colour=TANK, gap=0)


def axes(c, x0, y0, w, h, along, up):
    c.path([(x0, y0), (x0 + w + 0.25, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y0 + h + 0.25)], arrow="->", width=1.0)
    words(c, x0 + w + 0.25, y0 - 0.3, along, pos="left", colour="mutedtext", gap=0)
    words(c, x0 + 0.12, y0 + h + 0.22, up, pos="right", colour="mutedtext", gap=0)


@figure("t6-00-one-page", size=(FULL, H), kind="drawing",
        alt="Four panels. 1, the balance: ten moles of A go into a dotted line in each minute, three come out and seven react inside. 2, the film: a thin still layer between a stirred liquid and a wall, with the concentration falling in a straight line from one side to the other. "
            "3, the clock of a first-order reaction: of 100 molecules 50 are left after ten minutes, 25 after twenty and 12 or 13 after thirty. 4, the rate against the temperature: a curve that bends upwards, and at 360 K it is 2.15 times as high as at 350 K for a hill of 80 kilojoules for each mole.")
def four(c):
    page(c, FULL, H)
    a, b, p, q = (0.1, 4.3), (6.85, 4.3), (0.1, 0.15), (6.85, 0.15)
    frame(c, *a, 1, "In, out, made, used up")
    x, y = a
    box_line(c, x + 2.05, y + 0.95, x + 4.35, y + 3.1)
    for u, v in scatter(7, x + 2.25, y + 1.75, x + 4.15, y + 2.95, r=0.12, seed=4):
        mol(c, u, v, "A", r=0.12)
    words(c, x + 3.2, y + 1.35, "7 react", colour=LINE)
    c.arrow((x + 0.35, y + 2.0), (x + 1.95, y + 2.0), color="ink", width=1.6)
    c.arrow((x + 4.45, y + 2.0), (x + 6.05, y + 2.0), color="ink", width=1.6)
    words(c, x + 1.1, y + 2.4, "10 mol A", colour=A)
    words(c, x + 5.3, y + 2.4, "3 mol A", colour=A)
    words(c, x + W / 2, y + 0.45, "In a minute. Nothing piles up inside.")

    frame(c, *b, 2, "The still film")
    x, y = b
    y0, y1, xa, xb = y + 0.95, y + 3.3, x + 2.55, x + 4.0
    c.path([(x + 0.3, y0), (xa, y0), (xa, y1), (x + 0.3, y1)], closed=True, color=None, width=0, fill=tint(TANK, 0.86), layer=BACK)
    c.path([(xa, y0), (xb, y0), (xb, y1), (xa, y1)], closed=True, color=None, width=0, fill=tint(TANK, 0.95), layer=BACK)
    c.path([(xb, y0), (xb + 0.5, y0), (xb + 0.5, y1), (xb, y1)], closed=True, color=None, width=0, fill=tint(GREY, 0.45), layer=BACK)
    c.segment((xa, y0), (xa, y1), color=TANK, width=1.0, dash="dashed")
    c.path([(x + 0.3, y1 - 0.45), (xa, y1 - 0.45), (xb, y0 + 0.45)], color=A, width=2.2)
    words(c, x + 1.35, y1 - 0.85, "stirred", colour=LINE)
    c.text(((xa + xb) / 2, y0 + 0.28), r"$\delta$", color=LINE, gap=0)
    words(c, xb + 0.65, (y0 + y1) / 2, "surface", pos="right", colour=LINE, gap=0)
    c.arrow((xa + 0.75, y1 - 0.35), (xb - 0.05, y1 - 0.35), color="ink", width=1.4)
    words(c, x + W / 2, y + 0.45, "Half as thick, twice the flow.")

    frame(c, *p, 3, "First order: always the same share")
    x, y = p
    x0, y0, w, h = x + 0.95, y + 0.9, 4.9, 2.1
    axes(c, x0, y0, w, h, "minutes", "of 100 molecules of A")

    def at(u, v):
        return x0 + w * u / 40, y0 + h * v / 100

    curve(c, at, lambda t: 100 * math.exp(-K * t), 0, 40, colour=REAL)
    for t, n in ((0, "100"), (10, "50"), (20, "25"), (30, "12 or 13")):
        u, v = at(t, 100 * math.exp(-K * t))
        if t:
            c.segment((u, y0), (u, v), color=GREY, width=0.8, dash="dashed")
            words(c, u + 0.12, v + 0.22, n, pos="right", colour=A, gap=0)
            words(c, u, y0 - 0.3, str(t))
        else:
            words(c, x0 - 0.12, v, n, pos="left", colour=A, gap=0)

    frame(c, *q, 4, "Rate and temperature")
    x, y = q
    x0, y0, w, h = x + 0.6, y + 0.9, 5.0, 2.1
    axes(c, x0, y0, w, h, "", "rate constant")

    def go(t, k):
        return x0 + w * (t - 320) / 45, y0 + h * k / 3.1

    def fast(t):
        return math.exp(80000 / 8.314 * (1 / 350 - 1 / t))

    curve(c, go, fast, 320, 360.5, colour=MADE)
    for t, n in ((350, "1"), (360, "2.15")):
        u, v = go(t, fast(t))
        c.segment((u, y0), (u, v), color=GREY, width=0.8, dash="dashed")
        words(c, u - 0.12, v + 0.12, n, pos="left", colour=MADE, gap=0)
        words(c, u, y0 - 0.3, f"{t}")
    words(c, x0 + w + 0.25, y0 - 0.3, "K", colour="mutedtext")
    words(c, x0 + 1.75, y0 + 1.35, ["model: a hill of", "80 kJ/mol"], colour=LINE)


