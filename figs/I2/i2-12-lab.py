"""I2, Chapter 12, the paper lab, the problems and the summary: fig:exg-cards, fig:exg-cards-result, fig:exg-passport, fig:exg-three-drawings,
fig:exg-two-bottles, fig:exg-answer-bottles, fig:exg-answer-share, fig:exg-summary."""

import math

from _i2 import METAL, STRUT, page, shelves
from _i2_10 import Frame
from _i2_12 import P_FAST, P_SLOW, marked, spread
from _i2_12_draw import AMMONIA, EDGE, FAST, IN, NEW, OUT, SLOW, WATER_HUE, dot, panel, seat, square_card
from _i2_complex import brackets, octahedron

from chb.figlib import FULL, figure, tint


@figure("i2-12-card-exchange", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two sheets. Each has a circle in the middle, F on the left and S on the right, and six cards round it with the numbers 1 to 6. All cards show a W. "
            "Between them one card is turned over and shows a dot. Below: F changes in each turn, S only with two sixes.")
def cards(c):
    page(c, FULL, 2.55)
    for x, word, says, colour in ((2.9, "F", "one die: this field changes", FAST), (10.55, "S", "only with two sixes", SLOW)):
        y = 3.6
        panel(c, x - 2.7, 1.1, x + 2.7, 6.3, fill="white")
        c.circle((x, y), 0.5, fill="#CBD5E1", color=EDGE, width=1.1)
        c.text((x, y), STRUT + rf"\textbf{{{word}}}", gap=0)
        for k in range(6):
            p, q = seat(x, y, 1.6, k), seat(x, y, 2.28, k)
            c.rounded_rect(p[0] - 0.33, p[1] - 0.33, p[0] + 0.33, p[1] + 0.33, 0.04, fill="white", color="ink", width=1.0)
            c.text(p, STRUT + "W", gap=0, color=WATER_HUE)
            q = (p[0] + (0.6 if k in (1, 2) else -0.6 if k in (4, 5) else 0.6), p[1])
            c.label(q, str(k + 1), pos="center", gap=0, size="footnotesize", tick=True, color="mutedtext")
        c.text((x, 0.6), STRUT + says, gap=0, color=colour)
    x, y = 6.73, 4.1
    c.rounded_rect(x - 0.33, y - 0.33, x + 0.33, y + 0.33, 0.04, fill="#F1F5F9", color="ink", width=1.0)
    c.circle((x, y), 0.1, fill="ink", color="ink")
    c.text((x, y - 0.7), STRUT + "from", gap=0, color="mutedtext")
    c.text((x, y - 1.1), STRUT + "below", gap=0, color="mutedtext")


def band(turns, p):
    """The narrowest run of numbers that holds at least eight of ten games."""
    s = spread(turns, p)
    best = min(((b - a, -sum(s[a:b + 1]), a, b) for a in range(7) for b in range(a, 7) if sum(s[a:b + 1]) >= 0.8))
    return best[2], best[3]


@figure("i2-12-card-exchange-result", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The mean number of dots that are left against the turns from 0 to 40. F falls from 6 to 3 after four turns and to nearly 0 after 20. S falls "
            "slowly from 6 to 5.0 after 40 turns. Bands show where at least eight of ten games lie.")
def result(c):
    page(c, FULL, 2.8)
    f = Frame(c, 1.2, 1.25, 11.6, 6.4, (0, 41), (0, 6.3))
    f.axes((0, 5, 10, 20, 30, 40), (0, 1, 2, 3, 4, 5, 6), "turns", "dots that are left")
    for p, word, colour in ((P_FAST, "F", FAST), (P_SLOW, "S", SLOW)):
        both = [band(t, p) for t in range(41)]
        up, down = [f.at(t, b[1]) for t, b in enumerate(both)], [f.at(t, b[0]) for t, b in enumerate(both)]
        c.polygon(up + down[::-1], fill=tint(colour, 0.84), color=None, width=0)
    for p, word, colour in ((P_FAST, "F", FAST), (P_SLOW, "S", SLOW)):
        c.path([f.at(t / 4, marked(t / 4, p)) for t in range(161)], color=colour, width=2.0)
        c.text((f.x(40) + 0.2, f.y(marked(40, p)) + (0.15 if p == P_FAST else 0)), STRUT + rf"\textbf{{{word}}}", pos="right", gap=0, color=colour)
        for t in (5, 10, 20, 40):
            c.circle(f.at(t, marked(t, p)), 0.09, fill=colour, color=colour)
    assert abs(marked(40, P_SLOW) - 4.98) < 0.01 and abs(marked(4, P_FAST) - 2.9) < 0.05


ROWS = (("formula", r"$\mathrm{[Co(NH_3)_5(H_2O)]^{3+}}$"), ("neighbours and shape", "6, octahedron"), ("spin", "low"), ("oxidation number", ""),
        ("d electrons, unpaired", ""), ("half-life of the water", "24.5 hours at 27 °C"), ("mean stay of the water", ""), ("strongest constant", ""))


@figure("i2-12-problem-passport", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left: cobalt with five ammonia and one water at the corners of an octahedron, in brackets with the charge 3+. Right: a list. Formula, shape, "
            "low spin and the half-life of the water, 24.5 hours at 27 degrees, are filled in. Oxidation number, d electrons, mean stay and the "
            "strongest constant are empty.")
def passport(c):
    page(c, FULL, 2.6)
    octahedron(c, 2.65, 3.3, "Co", ["H2O"] + ["NH3"] * 5, s=1.45, r=0.42)
    brackets(c, 2.65, 3.3, "3+", w=2.05, h=2.2)
    x, w, h, y = 5.7, 7.6, 0.73, 6.25
    c.rounded_rect(x, y - h * len(ROWS), x + w, y, 0.1, color=METAL, width=1.1, fill="white")
    for k, (name, words) in enumerate(ROWS):
        at = y - (k + 0.5) * h
        if k:
            c.segment((x, at + h / 2), (x + w, at + h / 2), color="light", width=0.7)
        c.text((x + 0.18, at), STRUT + name, pos="right", gap=0, color="mutedtext")
        if words:
            c.text((x + 4.2, at), STRUT + words, pos="right", gap=0)
        else:
            c.segment((x + 4.2, at - 0.17), (x + 7.3, at - 0.17), color="mutedtext", width=0.8)


@figure("i2-12-problem-three-drawings", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Three metals. A has five round ligands and one empty place, with a round ligand and a square one in the water. B has seven neighbours, six round and "
            "one square. C has four round ligands and two empty places, with two round ligands and a square one in the water.")
def drawings(c):
    page(c, FULL, 2.0)
    for k, (word, taken, off) in enumerate((("A", ["old", None, "old", "old", "old", "old"], ((1.75, -0.6, 1), (1.65, 0.95, 0))),
                                            ("B", ["old", "old", "new", "old", "old", "old", "old"], ()),
                                            ("C", ["old", None, None, "old", "old", "old"], ((1.8, -0.75, 0), (1.65, 1.0, 0), (2.2, 0.15, 1))))):
        x0 = 0.15 + 4.45 * k
        panel(c, x0, 0.3, x0 + 4.25, 4.8)
        c.text((x0 + 0.4, 4.35), STRUT + rf"\textbf{{{word}}}", gap=0)
        x, y, n = x0 + 1.6, 2.4, len(taken)
        for j, kind in enumerate(taken):
            p = seat(x, y, 1.15, j, n)
            if kind:
                c.segment(seat(x, y, 0.42, j, n), seat(x, y, 0.92, j, n), color="ink", width=1.0)
            if kind == "old":
                dot(c, p, AMMONIA, 0.23)
            elif kind == "new":
                square_card(c, p, NEW, s=0.21, fill=NEW)
            else:
                c.circle(p, 0.23, fill="white", color="#94A3B8", width=0.9, dash="dotted")
        c.circle((x, y), 0.42, fill="#CBD5E1", color=EDGE, width=1.0)
        c.label((x, y), r"\mathrm{M}", pos="center", gap=0, size="footnotesize", tick=True)
        for u, v, new in off:
            if new:
                square_card(c, (x + u, y + v), NEW, s=0.21, fill=NEW)
            else:
                dot(c, (x + u, y + v), AMMONIA, 0.23)


COLOUR_M = lambda t: 0.4 * (1 - 0.5 ** (t / 1.0))
COLOUR_N = lambda t: 0.9 * (1 - 0.5 ** (t / 10.0))


def bottles(c, longest, ticks, marks):
    page(c, FULL, 2.55)
    f = Frame(c, 1.6, 1.2, 11.9, 5.8, (0, longest), (0, 1))
    f.axes(ticks, (0, 0.2, 0.4, 0.6, 0.8, 1), "minutes", "part of the metal that is in the complex", grid="both")
    for law, word, colour, dash in ((COLOUR_M, "M", "#1D4ED8", "solid"), (COLOUR_N, "N", "#B45309", "solid")):
        f.curve(law, color=colour, width=2.1, dash=dash)
        c.text((f.right + 0.2, f.y(law(longest))), STRUT + rf"\textbf{{{word}}}", pos="right", gap=0, color=colour)
    for t in marks:
        c.segment((f.x(t), f.low), (f.x(t), f.high), color="ink", width=1.0, dash="dashed")


@figure("i2-12-problem-two-bottles", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two curves against the minutes from 0 to 60. M climbs quickly to 0.4 and stays there, half of it after 1 minute. N climbs slowly to 0.89, half of "
            "0.9 after 10 minutes.")
def two_bottles(c):
    bottles(c, 60, (0, 10, 20, 30, 40, 50, 60), ())


@figure("i2-12-answer-two-bottles", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="The first 12 minutes of the two curves with a dashed line at 2 minutes, where M has 0.30 and N 0.12. The curves cross at 8.5 minutes.")
def answer_bottles(c):
    lo, hi = 1.0, 30.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if COLOUR_M(mid) > COLOUR_N(mid) else (lo, mid)
    assert abs(lo - 8.45) < 0.02
    bottles(c, 12, (0, 2, 4, 6, 8, 10, 12), (2,))


@figure("i2-12-answer-marked-share", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Two curves of the share of marked seats against the time in half-lives of a seat. In a large glass it climbs to 1, with 0.5 after one half-life. "
            "With as many free ligands as seats it climbs to 0.5, with 0.25 after one half of a half-life.")
def share(c):
    page(c, FULL, 2.5)
    f = Frame(c, 1.4, 1.2, 9.3, 5.7, (0, 4), (0, 1.02))
    f.axes((0, 0.5, 1, 2, 3, 4), (0, 0.25, 0.5, 0.75, 1), "time in half-lives of a seat", "share of the seats with a mark", grid="both")
    k = math.log(2)
    big, small = (lambda t: 1 - math.exp(-k * t)), (lambda t: 0.5 * (1 - math.exp(-2 * k * t)))
    assert abs(big(1) - 0.5) < 1e-9 and abs(small(0.5) - 0.25) < 1e-9
    for law, t, words, colour in ((big, 1, "a very large glass", "#1D4ED8"), (small, 0.5, "as many free as bound", "#B45309")):
        f.curve(law, color=colour, width=2.1)
        c.circle(f.at(t, law(t)), 0.1, fill=colour, color=colour)
        c.text((f.right + 0.2, f.y(law(4))), STRUT + words, pos="right", gap=0, color=colour)


@figure("i2-12-summary-strong-and-slow", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Three panels. 1, two axes: stable or not is a constant, inert or labile a time. 2, two shelves: three electrons below and none above is slow. 3, "
            "two ways: one out first through five, one in first through seven.")
def summary(c):
    page(c, FULL, 3.1)
    heads = ("two axes", "two shelves", "two ways")
    for k, word in enumerate(heads):
        x0 = 0.15 + 4.45 * k
        panel(c, x0, 0.2, x0 + 4.25, 7.6)
        c.text((x0 + 2.12, 7.1), STRUT + rf"\textbf{{{word}}}", gap=0)
    x, y = 1.05, 2.5
    c.arrow((x, y), (x + 2.9, y), color="ink", width=1.4)
    c.arrow((x, y), (x, y + 3.6), color="ink", width=1.4)
    for u, v, colour in ((1.0, 2.75, SLOW), (2.2, 0.75, FAST)):
        c.circle((x + u, y + v), 0.13, fill=colour, color=colour)
    c.label((x + 1.75, y + 3.15), r"\mathrm{[CrCl_2(H_2O)_4]^{+}}", pos="center", gap=0, color=SLOW, size="footnotesize", tick=True)
    c.label((x + 1.95, y + 1.18), r"\mathrm{[Ni(CN)_4]^{2-}}", pos="center", gap=0, color=FAST, size="footnotesize", tick=True)
    c.text((2.27, 1.95), STRUT + r"stable: a constant, $\beta$", gap=0)
    c.text((2.27, 1.35), STRUT + r"inert: a time, $1/k$", gap=0)
    c.text((x + 0.15, y + 3.55), STRUT + "slower", pos="right", gap=0, color="mutedtext")
    c.text((4.3, y + 0.28), STRUT + "stronger", pos="left", gap=0, color="mutedtext")
    x = 4.6 + 2.12
    shelves(c, x, 3.0, 2.0, 3, "high", names=False, w=0.6, side=0.62)
    c.text((x, 6.1), STRUT + "above: empty", gap=0, color="#7C3AED")
    c.text((x, 2.45), STRUT + "below: all three taken", gap=0, color="#0F6868")
    c.text((x, 1.5), STRUT + "slow with six neighbours", gap=0, color=SLOW)
    c.text((x, 0.95), STRUT + "all others are fast", gap=0, color=FAST)
    x = 9.05 + 2.12
    for y, n, words, says, colour in ((5.25, 5, "one out first: five", "the newcomer does not count", OUT), (2.35, 7, "one in first: seven", "the newcomer counts", IN)):
        for j in range(n):
            c.segment((x, y), seat(x, y, 0.72, j, n), color="ink", width=0.9)
            dot(c, seat(x, y, 0.72, j, n), NEW if n == 7 and j == 2 else AMMONIA, 0.15)
        c.circle((x, y), 0.28, fill="#CBD5E1", color=EDGE, width=1.0)
        c.text((x, y + 1.18), STRUT + words, gap=0, color=colour)
        c.text((x, y - 1.2), STRUT + says, gap=0, color="mutedtext")
