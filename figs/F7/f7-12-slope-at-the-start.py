"""F7, Chapter 12, fig:brk-slope. A single level is flat at the regular shape, and the two members of a pair have opposite slopes there."""

import math

from _f7_12 import MIRROR, NAME, TURN, line, page, paint, plot, six, small_row

from chb.figlib import FULL, figure

A = 0.2


def push(f, g):
    """The strength from f per ligand on z and g per ligand in the plane, when each step outward weakens the push by the same factor."""
    return lambda q: 2 * f * math.exp(-2 * A * q) + 4 * g * math.exp(A * q)


@figure("f7-12-slope-at-the-start", size=(FULL, 3.2), kind="graph",
        alt="Two graphs over the shift q, which is negative for a flat octahedron and positive for a long one. Left, the curve of a single level: it is flat at q = 0 and rises a little on both sides. Right, two curves that cross at q = 0: z squared falls with q, x squared minus y squared rises, and a broken line for their mean is flat at the crossing.")
def slopes(c):
    page(c, FULL, 3.2)
    pair = {"z2": push(1, 0.25), "x2": push(0, 0.75)}
    h = 1e-5
    s = {n: (f(h) - f(-h)) / (2 * h) for n, f in pair.items()}
    assert abs(s["z2"] + 3 * A) < 1e-6 and abs(s["x2"] - 3 * A) < 1e-6 and abs(push(1, 1)(h) - push(1, 1)(-h)) < 1e-9
    for k, (lo, mid) in enumerate(((0.75, 6.0), (7.4, 3.0))):
        p = plot(c, (lo, 2.45), (lo + 5.1, 7.35), (-1.15, 1.15), (mid - 1.15, mid + 1.15), "q", cross_at=mid - 1.15)
        c.arrow(p(0, mid - 1.15), p(0, mid + 1.15), color="muted", width=0.9)
        c.label((p(0, 0)[0], 7.6), "E", pos="center", size="small")
        if k == 0:
            line(c, p, push(1, 1), -1, 1, color="ink", width=2.4)
            c.segment(p(-0.45, 6), p(0.45, 6), color="#64748B", width=1.0, dash="dashed")
            c.text(p(0.62, 5.72), "flat", size="small")
            c.text((lo + 1.05, 7.35), "a single level", size="small", tick=True)
        else:
            line(c, p, lambda q: (pair["z2"](q) + pair["x2"](q)) / 2, -1, 1, color="#64748B", width=1.2, dash="dashed")
            for n, color in (("z2", TURN), ("x2", MIRROR)):
                line(c, p, pair[n], -1, 1, color=color, width=2.4)
                q = p(0.78, pair[n](1))
                c.label((q[0], q[1] + (-0.3 if n == "z2" else 0.5)), NAME[n], pos="center", size="small", color=color)
            c.text((lo + 0.9, 7.35), "a pair", size="small", tick=True)
            c.text(p(-0.78, 2.87), "mean", size="small", color="mutedtext")
        for q in (-1, 0, 1):
            places = tuple(tuple(x * (1 + (0.24 * q if a[2] else -0.12 * q)) for x in a) for a in ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)))
            paint(six(c, (28, 20, 0.62, (p(0.85 * q, 0)[0], 1.25)), places, r=0.17))
    assert small_row("Eg")
