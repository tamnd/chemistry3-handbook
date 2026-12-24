"""P6, Chapter 6, fig:oph-lab. The finished sheet of the lab: 18 measured points and the four gases."""

from _p6_06 import (EVEN, FACTOR, FULL, MANY, MARK, POINTS, SMALL, STORE, curve, even, follows, graph, measured, mixed, one_kind,
                    page, rect, words)

from chb.figlib import figure

GASES = (("one kind", one_kind, MANY, None, (206, 1.07)), ("para", lambda t: even(t)[2], EVEN, None, (171, 1.52)),
         ("stays", mixed, STORE, None, (171, 0.55)), ("follows", follows, FACTOR, "dashed", (88, 1.36)))


@figure("p6-06-lab-four-curves", size=(FULL, 3.3), kind="graph",
        alt="Heat from 0 to 1.6 R against 60 to 240 kelvin. The measured points lie along the gas that stays. The squares at 100, 150 and "
            "200 kelvin: one kind 1.05, 1.01, 1.01; para 0.74, 1.42, 1.39; stays 0.21, 0.54, 0.77; follows 0.89, 0.69, 0.79.")
def f(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.5, 1.35, 12.9, 7.5), (60, 240), (0, 1.6), [60, 80, 100, 120, 140, 160, 180, 200, 220, 240], [0, 0.5, 1, 1.5], "$T$ / K",
              r"$C_\mathrm{rot}\,/\,R$")
    for name, h, color, dash, at in GASES:
        lo = 60
        while h(lo) > 1.6:
            lo += 0.5
        curve(c, g, h, lo, 240, color, name, at, dash=dash, width=0.9)
        for t in (100, 150, 200):
            x, y = g(t, h(t))
            rect(c, x - 0.1, y - 0.1, x + 0.1, y + 0.1, color=color, fill="white", width=1.3, layer=MARK)
    pts = [(t, v) for t, v in POINTS if 60 < t < 232.5]
    assert len(pts) == 18, len(pts)
    measured(c, [g(*p) for p in pts], r=0.075)
    words(c, *g(140, 0.18), "dots: measured", pos="right", size=SMALL)
    words(c, *g(140, 0.07), "squares: computed for the table", pos="right", size=SMALL)
