"""T6, Chapter 8, Section 4. Six ideal pieces, and what each does to a sharp pulse."""

import math

from _t6 import GREY, REAL, TANK, TUBE, WRONG, page, panel, says, tint, words
from _t6_08 import FULL, figure

H = 3.5


def pot(c, x, y, w=1.0, h=0.85, extra=None):
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=TANK, width=1.8)
    c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 0.65), (x - w / 2, y + 0.65)], closed=True, color=None, width=0, fill=tint(TANK, 0.75))
    c.segment((x, y + 0.22), (x, y + 1.05), color="ink", width=1.2)
    c.segment((x - 0.22, y + 0.22), (x + 0.22, y + 0.22), color="ink", width=2.0)


def small(c, x, y, f, spikes=(), w=2.7, h=0.95, old=None):
    """A little graph without numbers: f is the smooth part over 0 to 3, a spike is (time, height)."""
    c.path([(x, y), (x + w + 0.2, y)], arrow="->", width=0.9)
    c.path([(x, y), (x, y + h + 0.2)], arrow="->", width=0.9)
    if old:
        c.path([(x + w * i / 90, y + h * old(i / 30)) for i in range(91)], color=GREY, width=1.0, dash="dashed")
    if f:
        c.path([(x + w * i / 180, y + h * f(i / 60)) for i in range(181)], color=REAL, width=1.8)
    for u, v in spikes:
        c.segment((x + w * u / 3, y), (x + w * u / 3, y + h * v), color=REAL, width=2.4)


@figure("t6-08-pieces", size=(FULL, H), kind="drawing",
        alt="Six cards. A tank: the pulse becomes an exponential. A tube: the pulse comes later and stays sharp. A short path round a tank: a needle at once, then a lower exponential. A dead corner in a tank: the exponential starts higher and falls faster. A side room that exchanges slowly with a tank: a fast fall and a long thin tail. A loop: several needles at equal distances, each lower than the one before.")
def way(c):
    page(c, FULL, H)
    e = lambda x: math.exp(-x)  # noqa: E731
    cards = ("a tank", "a tube", "a short path", "a dead corner", "a side room", "a loop")
    for k, name in enumerate(cards):
        x, y = 0.1 + 4.47 * (k % 3), 4.6 - 4.0 * (k // 3)
        panel(c, x, y, x + 4.3, y + 3.85, name)
        m, b = x + 2.15, y + 1.95
        inn, out = (x + 0.35, b + 0.42), (x + 4.0, b + 0.42)
        if k in (0, 2, 3, 4):
            pot(c, m, b)
            c.arrow(inn, (m - 0.56, b + 0.42), width=1.2)
            c.arrow((m + 0.56, b + 0.42), out, width=1.2)
        if k == 1:
            c.path([(m - 1.1, b + 0.2), (m + 1.1, b + 0.2), (m + 1.1, b + 0.64), (m - 1.1, b + 0.64)], closed=True, color=None, width=0, fill=tint(TUBE, 0.8))
            for v in (0.2, 0.64):
                c.segment((m - 1.1, b + v), (m + 1.1, b + v), color=TUBE, width=1.8)
            c.arrow(inn, (m - 1.15, b + 0.42), width=1.2)
            c.arrow((m + 1.15, b + 0.42), out, width=1.2)
        if k == 2:
            c.path([(x + 0.75, b + 0.42), (x + 0.75, b - 0.22), (x + 3.5, b - 0.22), (x + 3.5, b + 0.36)], color=WRONG, width=1.5, arrow="->")
        if k == 3:
            c.path([(m + 0.5, b), (m + 0.5, b + 0.42), (m + 0.08, b)], closed=True, color=WRONG, width=1.2, fill=tint(GREY, 0.4))
        if k == 4:
            c.path([(m + 0.6, b - 0.12), (m + 1.2, b - 0.12), (m + 1.2, b + 0.26), (m + 0.6, b + 0.26)], closed=True, color=TANK, width=1.4, fill=tint(TANK, 0.6))
            c.segment((m + 0.33, b + 0.1), (m + 0.78, b + 0.1), color="ink", width=1.1, arrow="<->")
        if k == 5:
            c.path([(m - 0.7, b + 0.2), (m + 0.7, b + 0.2), (m + 0.7, b + 0.64), (m - 0.7, b + 0.64)], closed=True, color=None, width=0, fill=tint(TUBE, 0.8))
            for v in (0.2, 0.64):
                c.segment((m - 0.7, b + v), (m + 0.7, b + v), color=TUBE, width=1.8)
            c.arrow(inn, (m - 0.75, b + 0.42), width=1.2)
            c.arrow((m + 0.75, b + 0.42), out, width=1.2)
            c.path([(m + 1.2, b + 0.42), (m + 1.2, b + 1.0), (m - 1.2, b + 1.0), (m - 1.2, b + 0.5)], color=TUBE, width=1.5, arrow="->")
        f = {0: e, 2: lambda x: 0.75 * math.exp(-0.75 * x), 3: lambda x: 1.12 * math.exp(-1.6 * x), 4: lambda x: 0.85 * math.exp(-2.2 * x) + 0.17 * math.exp(-0.35 * x)}.get(k)
        spikes = {1: ((1.5, 1.05),), 2: ((0.03, 1.15),), 5: ((0.5, 1.05), (1.0, 0.68), (1.5, 0.44), (2.0, 0.28), (2.5, 0.18))}.get(k, ())
        small(c, x + 0.75, y + 0.3, f, spikes, old=e if k in (2, 3, 4) else None)
    says(c, 13.3, 0.25, "drawn, dashed: the tank without the fault")
