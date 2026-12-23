"""I1, Chapter 3, Section 5: high places that stay quiet, two ways out of one valley, and six maps in one frame."""

import numpy as np
from _i1_03 import DOWN, F, FINE, MAPS, MARK, PULL, PUSH, frame, height, lines, near, page, slope, tex, tint, trace

from chb.figlib import FULL, figure, photo


def hump(x, a, b, ya, yb, top):
    """A smooth way from (a, ya) over `top` to (b, yb)."""
    m = (a + b) / 2
    t = np.where(x < m, (x - a) / (m - a), (b - x) / (b - m))
    return np.where(x < m, ya, yb) + (top - np.where(x < m, ya, yb)) * 0.5 * (1 - np.cos(np.pi * np.clip(t, 0, 1)))


def way(c, X, Y, a, b, ya, yb, top, color, dash="solid", width=2.2):
    xs = np.linspace(a, b, 160)
    c.path([(X(x), Y(y)) for x, y in zip(xs, hump(xs, a, b, ya, yb, top), strict=True)], color=color, width=width, dash=dash)


@figure("i1-03-perchlorate-on-mars", size=(0.8 * FULL, 3.2), kind="photograph",
        alt="A photograph from above of a trench in red soil. In the upper part white ice lies free on the floor of the trench. "
            "Loose stones lie at the lower end, and the left side is in shadow.")
def perchlorate_on_mars(c):
    p = photo.show(c, photo.read("photos/mars-ice-trench"), width=6.6, at=(0, 0))
    p.label((262, 95), "ice of water", to=(3.9, 0.35))
    p.label((455, 300), "red soil", to=(1.4, -0.6))


@figure("i1-03-high-and-quiet", size=(0.95 * FULL, 2.6), kind="graph",
        alt="An energy profile. Perchlorate stands high on the left, chloride low on the right, with an arrow of 1071 kJ/mol "
            "between the two heights. The way from left to right goes over a hill that is dashed and carries a question mark "
            "in place of a number.")
def high_and_quiet(c):
    page(c, 0.95 * FULL, 2.6)
    drop = F * (height("Cl", "acid", 7) - height("Cl", "acid", -1))
    near(drop, 1071, 0)
    k, y0 = 3.4 / 1071, 4.3

    def X(x):
        return x

    def Y(e):
        return y0 + k * e

    c.arrow((0.9, 0.4), (0.9, 6.3), width=1.0)
    c.text((1.1, 6.1), "Gibbs energy", size=FINE, pos="right", gap=0)
    c.segment((1.5, Y(0)), (3.6, Y(0)), width=2.6, color=PULL)
    c.segment((8.6, Y(-drop)), (10.9, Y(-drop)), width=2.6, color=PULL)
    way(c, X, Y, 3.6, 8.6, 0, -drop, 430, PUSH, dash="dashed")
    c.label((2.4, Y(0)), tex("ClO4-"), pos="above", gap=4)
    c.label((9.75, Y(-drop)), tex("Cl-"), pos="above", gap=4)
    c.label((6.1, Y(430) + 0.3), "?", pos="center", color=PUSH, size="Large")
    c.segment((3.6, Y(0)), (10.2, Y(0)), width=0.7, color="muted")
    c.arrow((10.2, Y(0)), (10.2, Y(-drop) + 0.05), width=1.6, color=DOWN)
    c.label((10.2, Y(-0.42 * drop)), r"1071", pos="right", gap=5, color=DOWN)
    c.label((10.2, Y(-0.58 * drop)), r"\mathrm{kJ/mol}", pos="right", gap=5, color=DOWN, size=FINE)
    lines(c, 1.5, 3.2, ("The map knows", "the two ends."), 0.5)
    lines(c, 7.7, 5.7, ("It does not know", "what lies between."), 0.5)


@figure("i1-03-peroxide-with-and-without", size=(FULL, 2.5), panels=2, kind="graph",
        alt="Two energy profiles to the same scale. In both, hydrogen peroxide stands 103 kJ/mol above water and oxygen. Left, "
            "without a catalyst, the hill between them is 210 kJ/mol high. Right, with catalase, it is 13 kJ/mol high.")
def peroxide(left, right):
    near(2 * F * (height("O", "acid", -1) - height("O", "acid", -2) / 2), 103, 0)       # two atoms of oxygen
    for c, top, words, colour in ((left, 210, "nothing added", PUSH), (right, 13, "with catalase", MARK)):
        c.view(0, 6.6, 0, 6.35)
        k, y0 = 0.0145, 2.35

        def Y(e, k=k, y0=y0):
            return y0 + k * e

        c.arrow((0.35, 0.3), (0.35, 6.0), width=1.0)
        c.text((0.5, 5.9), "kJ/mol", size=FINE, pos="right", gap=0)
        c.segment((0.7, Y(0)), (2.1, Y(0)), width=2.6, color=PULL)
        c.segment((4.6, Y(-103)), (6.4, Y(-103)), width=2.6, color=PULL)
        way(c, lambda x: x, Y, 2.1, 4.6, 0, -103, top, colour)
        c.label((1.35, Y(0)), tex("H2O2"), pos="below", gap=5, size=FINE)
        c.label((5.5, Y(-103)), tex("H2O") + r" + \frac{1}{2}\," + tex("O2"), pos="below", gap=4, size=FINE)
        c.segment((2.1, Y(0)), (5.6, Y(0)), width=0.7, color="muted")
        c.arrow((5.5, Y(0)), (5.5, Y(-103) + 0.04), width=1.5, color=DOWN)
        c.label((5.5, Y(-50)), "103", pos="right", gap=4, size=FINE, color=DOWN)
        if top > 100:
            c.arrow((3.35, Y(0)), (3.35, Y(top) - 0.06), width=1.5, color=colour)
            c.label((3.35, Y(top)), "210", pos="above", gap=5, size=FINE, color=colour)
        else:
            c.label((3.35, Y(top)), "13", pos="above", gap=5, size=FINE, color=colour)
        c.caption = words


@figure("i1-03-three-questions", size=(FULL, 2.35), kind="drawing",
        alt="A table with three rows. Which way? The map answers, and it does not see your amounts. How far? The constant and "
            "your amounts answer, and they do not see the time. How fast? A measurement with a clock answers, and it does not "
            "see where the way ends.")
def three_questions(c):
    page(c, FULL, 2.35)
    cols = (0.1, 3.4, 8.4)
    for x, s in zip(cols, ("the question", "the tool", "what it does not see"), strict=True):
        c.text((x + 0.15, 5.5), s, size=FINE, pos="right", gap=0, color="muted")
    c.segment((0.1, 5.15), (13.35, 5.15), width=0.8)
    for i, (q, tool, blind, colour) in enumerate((("Which way?", ("the map, for standard", "conditions"), ("your real amounts, and any", "species that is not drawn"), PULL),
                                                  ("How far?", (r"the constant $K$ and", "your real amounts"), ("the time",), MARK),
                                                  ("How fast?", ("a measurement with", "a clock"), ("where the reaction ends",), PUSH))):
        y = 4.15 - 1.65 * i
        c.rounded_rect(0.1, y - 0.7, 13.35, y + 0.8, 0.1, fill=tint(colour, 0.9), color="none", width=0)
        c.text((cols[0] + 0.15, y + 0.05), q, pos="right", gap=0, color=colour)
        for x, rows in ((cols[1], tool), (cols[2], blind)):
            lines(c, x + 0.15, y + 0.05 + 0.25 * (len(rows) - 1), rows, 0.5)


@figure("i1-03-fish-bones-of-elements", size=(FULL, 3.55), kind="graph",
        alt="Six redox maps at pH 0 in one frame. Chlorine climbs steeply to 9.742 volts at +7, nitrogen to 6.246 at +5, "
            "manganese falls to -2.364 at +2 and climbs to 5.196 at +7. Oxygen comes down to -2.458 at -2. Sulfur stays "
            "nearly flat after +4, near 2. Phosphorus falls to -2.011 at +5.")
def fish_bones(c):
    page(c, FULL, 3.55)
    f = frame(c, (1.2, 0.95, 12.2, 8.4), (-3.6, 7.9), (-3, 10.6), range(-2, 11, 2), range(-3, 8))
    for e, colour, dash, at in (("Cl", "#3F7D20", "solid", (7.35, 9.75)), ("N", PULL, "solid", (5.4, 6.4)), ("Mn", "#86198F", "dashed", (7.4, 5.2)),
                                ("S", "#A16207", "solid", (6.4, 2.15)), ("P", "#C2410C", "dashed", (5.4, -2.05)), ("O", "#BE123C", "solid", (-2.4, -2.1))):
        pts = [(z, h) for z, _, h in MAPS[e, "acid"]]
        trace(f, pts, color=colour, dash=dash, width=1.8)
        for z, h in pts:
            if z or e == "Cl":
                c.point(f(z, h), r=2.5, color=colour if z else "ink")
        c.label(f(*at), rf"\mathrm{{{e}}}", pos="center", color=colour)
    near(slope("S", "acid", 6, 4), 0.158), near(slope("O", "acid", 0, -2), 1.229)
