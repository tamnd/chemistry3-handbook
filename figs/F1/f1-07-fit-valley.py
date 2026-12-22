"""F1, Chapter 7, fig:req-fit-valley. How far the curve of the chain is from the six readings of 1905, for each pair of half-lives."""

import math

from _f1_07 import B, C, FIELD
from _f1_07_rod import FAST, READINGS, SLOW, misfit, share

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

LOW, HIGH = math.log10(20), math.log10(1500)
PAIRS = ((SLOW, FAST, B), (FAST, SLOW, C), (SLOW, 90, FIELD))
assert [round(misfit(p, q), 1) for p, q, _ in PAIRS] == [1.1, 1.1, 9.8]
assert max(min(misfit(s, h / 2) for h in range(60, 200)) for s in (400, 660, 1000)) < 1.5


def row(d, level):
    """For log10(first / second) = d: the lowest and the highest mean logarithm with a misfit below the level."""
    inside = [m for m in (1.4 + 0.002 * i for i in range(801)) if misfit(10 ** (m + d / 2), 10 ** (m - d / 2)) < level]
    if not inside:
        return None
    lo, hi = max(inside[0], LOW + abs(d) / 2), min(inside[-1], HIGH - abs(d) / 2)
    return (lo, hi) if lo < hi else None


def zones(level):
    """The polygons of the pairs with a misfit below the level."""
    out, run = [], []
    for i in range(-190, 191):
        r = row(i * 0.01, level)
        if r:
            run.append((i * 0.01, *r))
        elif run:
            out.append(run)
            run = []
    if run:
        out.append(run)
    return [[(m + d / 2, m - d / 2) for d, m, _ in z] + [(m + d / 2, m - d / 2) for d, _, m in reversed(z)] for z in out]


GOOD, FAIR = zones(2), zones(5)
assert len(GOOD) == 2 and len(FAIR) == 1               # two deep places, one band


@figure("f1-07-fit-valley", size=(FULL, 3.3), kind="graph",
        alt="Left: a map with the half-life of the first step across and that of the second step upwards, both from 20 to 1,500 minutes on logarithmic axes. "
            "A light band runs in an arch and has two dark places, one at 660 and 55 and one at 55 and 660. Right: the six readings with two curves that "
            "lie on each other and pass through them, and a third one for 660 and 90 minutes that runs too low.")
def fit_valley(c):
    f = ph.Frame(c, (LOW, HIGH), (LOW, HIGH), box=(0, 0, 7.6, 7.6))
    marks = (30, 100, 300, 1000)
    f.axes("", "", "", "", xticks=[math.log10(m) for m in marks], yticks=[math.log10(m) for m in marks],
           xticklabels=[str(m) for m in marks], yticklabels=[str(m) for m in marks], over=0.2)
    c.text((0.3, 8.05), "half-life of B → C (min)", pos="right", gap=0)
    c.text((3.8, -1.35), "half-life of A → B (min)", pos="center")
    for z in FAIR:
        c.polygon([f(*p) for p in z], fill=tint(FIELD, 0.8), color=None, width=0)
    for z in GOOD:
        c.polygon([f(*p) for p in z], fill=tint(FIELD, 0.45), color=None, width=0)
    c.segment(f(LOW, LOW), f(HIGH, HIGH), color="muted", width=0.8, dash="dashed")
    g = ph.Frame(c, (0, 360), (0, 1.1), box=(11.2, 0, 19.4, 7.6))
    g.axes("t", "activity", "min", "", xticks=(0, 120, 240, 360), yticks=(0, 0.5, 1), yticklabels=("0", "0.5", "1"), over=0.3)
    for i, (p, q, colour) in enumerate(PAIRS):
        c.points([f(math.log10(p), math.log10(q))], color=colour, r=3.4)
        c.curve(g.fn(lambda t, p=p, q=q: share(t, p, q)), color=colour, width=(2.6, 1.2, 1.4)[i], dash="dashed" if i == 1 else "solid")
        c.segment(g(150, 0.44 - 0.12 * i), g(180, 0.44 - 0.12 * i), color=colour, width=(2.6, 1.2, 1.4)[i], dash="dashed" if i == 1 else "solid")
        c.text(g(190, 0.44 - 0.12 * i), f"{p} and {q}", pos="right", gap=0, color=colour)
    c.points([g(t, y) for t, y in READINGS], color="ink", r=3)
    c.view(-1.3, 20.8, -1.8, 8.6)
