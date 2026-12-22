"""P2, Chapter 10, fig:sto-hyperbola. The map of calcium and carbonate with the curve of calcite."""

import math

from _p2_10 import KSP, MARK, STONE, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

K = KSP * 1e12                                       # in (micromole per litre) squared
HIGH, LOW = (260, 120), (60, 10)


def to_curve(p):
    """Along the line at 45 degrees from p to the curve."""
    half, mean = (p[0] - p[1]) / 2, (p[0] + p[1]) / 2
    r = math.sqrt(half * half + K)
    return r + half, r - half, r - mean


for p in (HIGH, LOW):
    q = to_curve(p)
    assert abs(q[0] * q[1] - K) < 1e-6 * K and abs((q[0] - p[0]) - (q[1] - p[1])) < 1e-9
assert to_curve(HIGH)[2] < 0 < to_curve(LOW)[2]


@figure("p2-10-ksp-hyperbola", size=(FULL, 3.0), kind="graph",
        alt="A map with calcium on the flat axis from 0 to 400 and carbonate on the upright axis from 0 to 160 micromoles in "
            "a litre. A falling curve separates a pale area below from a sand area above. From a point above it an arrow "
            "goes down and left to the curve. From a point below it an arrow goes up and right. A dot marks the point of "
            "the curve with 58 of both.")
def hyperbola(c):
    f = pl.Frame(c, (0, 400), (0, 160), box=(0, 0, 18, 7.2))
    pts = [f(K / 160 * (400 * 160 / K) ** (t / 80), K / (K / 160 * (400 * 160 / K) ** (t / 80))) for t in range(81)]
    c.path([*pts, f(400, 160)], closed=True, color=None, fill=tint(STONE, 0.45), layer=BACK)
    f.axes(ch.tex("Ca^2+"), ch.tex("CO3^2-"), xunit="\\text{µmol/L}", yunit="\\text{µmol/L}", xticks=[0, 100, 200, 300, 400],
           yticks=[0, 50, 100, 150], grid=False)
    c.segment(f(0, 0), f(160, 160), color="muted", width=0.8, dash="dashed")
    c.path(pts, color="ink", width=1.8)
    for p in (HIGH, LOW):
        q = to_curve(p)
        c.circle(f(*p), 0.16, color="ink", width=0.8, fill="white")
        c.arrow(f(*p), f(q[0], q[1]), color=MARK, width=1.6)
    r = math.sqrt(K)
    assert round(r) == 58
    c.circle(f(r, r), 0.17, color=None, fill=MARK)
    c.text(f(75, 62), "a stone in pure water", pos="right", gap=0)
    c.text(f(272, 122), "too full, stone forms", pos="right", gap=0)
    c.text(f(262, 42), "full, on the curve", pos="right", gap=0)
    c.arrow(f(300, 35), f(300, 13), width=0.8)
    c.text(f(68, 8), "thin, stone dissolves", pos="right", gap=0)
