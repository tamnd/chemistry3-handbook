"""F3, Chapter 11, fig:man-summary-map. The chapter in three pictures: split the scatter, foretell it, test it with a known value."""

import math

from _f3_11 import IN, KNOWN, NINE, OUT, TRIALS, horwitz, mean, ordered, tint

from chb.figlib import FULL, figure


@figure("f3-11-summary-map", size=(FULL, 2.2), panels=3, cols=3, kind="graph",
        alt="Three panels. Left: nine columns of dots for the iodine with a short arrow inside a column and a long arrow between columns. Middle: the "
            "curve of Horwitz as a trumpet that opens to the right. Right: a dot with its bar beside a green band of a known value.")
def summary_map(a, b, c):
    def y(v):
        return 1.9 * (v - 90) / 125
    for k, (name, v) in enumerate(ordered(NINE)):
        for r in v:
            a.point((0.15 + 0.2 * k, y(r)), color=OUT if name == "L137" else IN, r=1.8)
    a.segment((0, 0), (1.95, 0), width=0.6)
    a.arrow((0.05, y(130)), (0.05, y(157.6)), color=OUT, width=1.4)
    a.label((0.1, y(166)), r"s_\mathrm{L}", pos="above", gap=0, color=OUT)
    a.arrow((0.52, y(97)), (0.52, y(103.4)), color=IN, width=1.4)
    a.label((0.55, y(99)), r"s_\mathrm{r}", pos="right", gap=3, color=IN)
    a.caption = "split it"
    pts = [(0.19 * e, 0.95 + 0.0185 * horwitz(10.0 ** -e)) for e in [k / 4 for k in range(37)]]
    low = [(u, 1.9 - v) for u, v in pts]
    b.polygon([*pts, *reversed(low)], fill=tint(IN, 0.85), color=tint(IN, 0.85), width=0.2)
    b.path(pts, color=IN, width=1.3)
    b.path(low, color=IN, width=1.3)
    b.segment((0, 0.95), (1.8, 0.95), color="muted", width=0.6, dash="dashed")
    for name in ("iodine, tablets", "cadmium, chocolate"):
        f, p = TRIALS[name]
        b.point((-0.19 * math.log10(f), 0.95 + 0.0185 * p), color=OUT, r=2.6)
    b.text((0.9, 0.0), "less and less", pos="center", size="footnotesize")
    b.caption = "foretell it"
    c.polygon([(0.75, 0.1), (1.15, 0.1), (1.15, 1.8), (0.75, 1.8)], fill=tint(KNOWN, 0.75), color=tint(KNOWN, 0.75), width=0.2)
    c.segment((0.95, 0.1), (0.95, 1.8), color=KNOWN, width=1.2)
    for yy, x, half, color in ((1.35, 1.12, 0.3, IN), (0.6, 1.65, 0.12, OUT)):
        c.segment((x - half, yy), (x + half, yy), color=color, width=1.6)
        c.point((x, yy), color=color, r=3)
    c.text((1.45, 1.35), "passes", pos="right", gap=3, size="footnotesize", color=IN)
    c.text((1.65, 0.6), "fails", pos="above", gap=5, size="footnotesize", color=OUT)
    c.segment((0.2, 0.1), (2.0, 0.1), width=0.6)
    c.caption = "test it"
    assert mean
