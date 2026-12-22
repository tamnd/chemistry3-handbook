"""F1, Chapter 6, fig:var-work-areas. The work on the three ways, as three areas."""

from _f1_06 import p
from _f1_06b import END, P1, P2, START, TB, WAYS, WORK

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

AREA = "#2F6E3F"


@figure("f1-06-work-areas", size=(FULL, 2.25), kind="graph",
        alt="Three graphs of the pressure against the volume, from 10 to 20 litres, all with the same start at 2.48 bar and the same end "
            "at 1.24 bar. On way A the pressure falls along a curve, and the area is 1718 joules. On way B it stays high and falls at "
            "the end, and the area is 2479 joules. On way C it falls first and stays low, and the area is 1239 joules.")
def work_areas(c):
    for i, (way, words) in enumerate((("A", "bath of 25 °C"), ("B", "first heated"), ("C", "first cooled"))):
        x = 5.65 * i
        f = ph.Frame(c, (5, 25), (0, 3), box=(x, 0, x + 4.3, 3.9))
        parts = [((p(*a), a[1]), (p(*b), b[1]), held) for a, b, held in WAYS[way]]
        top = [(v, p(TB, v)) for v in [10 + 0.25 * k for k in range(41)]] if way == "A" else \
              [(v, P1 if way == "B" else P2) for v in (10, 20)]
        c.polygon([f(10, 0), *(f(v, h) for v, h in top), f(20, 0)], fill=tint(AREA, 0.65), color="none", width=0)
        f.axes("", "", "", "", xticks=(10, 20), yticks=(0, 1, 2, 3), over=0.25)
        if way == "A":
            c.curve([f(*q) for q in top], color=parts[0][2], width=2.0)
        else:
            for (h0, v0), (h1, v1), held in parts:
                c.segment(f(v0, h0), f(v1, h1), color=held, width=2.0)
        for q in (START, END):
            c.point(f(q[1], p(*q)), r=2.6)
        c.text(f(15, 0.55), f"{WORK[way]:.0f} J", pos="center", color=AREA)
        c.text((x + 2.15, 4.55), f"{way}: {words}", pos="center")
        c.text((x + 4.4, -0.95), "volume (L)", pos="left", gap=0, size="footnotesize")
    c.text((-0.55, 5.2), "pressure (bar)", pos="right", gap=0, size="footnotesize")
