"""F3, Chapter 12, fig:awt-roof-of-carbon-dioxide. The sum of two flat shapes: the shape of the molar mass of carbon dioxide, with the
middle 95 percent shaded. The flat shapes are those of NIST TN 1900, example E8 (refs/possolo2015.yaml)."""

from _f3_12 import CO2, MEAN, OTHER, ends, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = ends("C")
P, Q = ends("O")
W, V = B - A, 2 * (Q - P)                 # widths of the two flat shapes, W the larger
LOW, HIGH = A + 2 * P, B + 2 * Q
MID = (LOW + HIGH) / 2


def height(x):
    """The height of the roof at x, with the top at 1."""
    return max(0.0, min(1.0, (x - LOW) / V, (HIGH - x) / V))


# one tail has 2.5 percent of the area W (top at 1): t^2 / (2 V) = 0.025 W
TAIL = (0.05 * W * V) ** 0.5
INSIDE = (LOW + TAIL, HIGH - TAIL)
assert [f"{v:.4f}" for v in INSIDE] == ["44.0080", "44.0108"]
N = 20000
_x = [LOW + (HIGH - LOW) * (k + 0.5) / N for k in range(N)]
_area = sum(height(x) for x in _x)
assert abs((sum(height(x) * (x - MID) ** 2 for x in _x) / _area) ** 0.5 - CO2[1]) < 1e-6
assert abs(sum(height(x) for x in _x if INSIDE[0] < x < INSIDE[1]) / _area - 0.95) < 1e-3


@figure("f3-12-roof-of-carbon-dioxide", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="A shape like a roof with a flat top over the axis of the molar mass of carbon dioxide. It rises from 44.0077, is flat "
            "between 44.0091 and 44.0097, and falls to 44.0111. The part between 44.0080 and 44.0108 is shaded.")
def roof(c):
    f = ph.Frame(c, (44.0071, 44.0117), (0, 1.45))
    edge = [LOW, LOW + V, HIGH - V, HIGH]
    middle = [INSIDE[0], LOW + V, HIGH - V, INSIDE[1]]
    c.polygon([f(INSIDE[0], 0), *(f(x, height(x)) for x in middle), f(INSIDE[1], 0)], fill=tint(MEAN, 0.78), color=None)
    c.path([f(x, height(x)) for x in edge], color=MEAN, width=1.5)
    c.path([f(44.0071, 0), f(44.0117, 0)], width=0.8)
    for t in (44.008, 44.009, 44.010, 44.011):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.3f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(f(MID, 0.45), "95 percent", color=MEAN)
    c.arrow(f(MID, 1.12), f(MID + CO2[1], 1.12), color=OTHER, width=0.9)
    c.arrow(f(MID, 1.12), f(MID - CO2[1], 1.12), color=OTHER, width=0.9)
    c.text(f(MID, 1.3), "0.0007 to each side", color=OTHER)
