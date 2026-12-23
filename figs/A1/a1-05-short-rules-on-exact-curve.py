"""A1, Chapter 5, fig:abt-short-rules. The four short rules of P2, each drawn where it is off by less than 0.02."""

import math

from _a1_05 import ANALYTE, FLASK, INDICATOR, PRODUCT, SOFT, STRUT, TITRANT, dot, draw, graph, page, ph_at, volume, way

from chb.figlib import FULL, figure

PK, C, V0 = 4.757, 0.1, 25.0


def buffer(v):
    return PK + math.log10(v / (V0 - v))


def excess(v):
    return 14 + math.log10(C * (v - V0) / (V0 + v))


def borders(rule, a, b, n=40000):
    """The first and the last volume in (a, b) where the rule is off by less than 0.02 all along the way between them."""
    good = [v for v in (a + (b - a) * (i + 0.5) / n for i in range(n)) if abs(rule(v) - ph_at(v, FLASK)) < 0.02]
    return good[0], good[-1]


B, E = borders(buffer, 0.5, 25.0, 5000), borders(excess, 25.0, 40.0, 5000)
START, SALT = (PK - math.log10(C)) / 2, 7 + (PK + math.log10(C / 2)) / 2
assert [f"{x:.2f}" for x in (START, ph_at(0, FLASK), SALT, ph_at(25, FLASK))] == ["2.88", "2.88", "8.73", "8.73"]
assert abs(B[0] - 1.54) < 0.02 and abs(B[1] - 24.98) < 0.01 and abs(E[0] - 25.02) < 0.01, (B, E)


@figure("a1-05-short-rules-on-exact-curve", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="The exact curve as a wide grey band. On it a green line for the buffer rule from 1.54 to 24.98 mL, an orange line for the hydroxide rule from 25.02 mL on, a blue "
            "dot at the start with pH 2.88 and a violet dot at 25.00 mL with pH 8.73.")
def rules(c):
    page(c, FULL, 2.85)
    f = graph(c, (0, 40), (0, 14), (1.2, 1.15, 13.0, 6.25), range(0, 41, 5), range(0, 15, 2))
    draw(c, f, way(lambda p: volume(p, FLASK), 0, 40), SOFT, 6.5)
    draw(c, f, [(v, buffer(v)) for v in [B[0] + (B[1] - B[0]) * (1 - (1 - i / 300) ** 3) for i in range(301)]], PRODUCT, 1.8)
    draw(c, f, [(v, excess(v)) for v in [E[0] + (40 - E[0]) * (i / 300) ** 3 for i in range(301)]], TITRANT, 1.8)
    dot(c, f(0, START), ANALYTE, 0.13)
    dot(c, f(25, SALT), INDICATOR, 0.13)
    c.text(f(0.7, 2.1), STRUT + "weak acid", pos="right", color=ANALYTE)
    c.text(f(12.5, 6.1), STRUT + "buffer: 1.5 to 24.98 mL", color=PRODUCT)
    c.text(f(25.8, 8.6), STRUT + "weak base", pos="right", color=INDICATOR)
    c.text(f(32.4, 10.45), STRUT + "extra hydroxide: from 25.02 mL", color=TITRANT)
