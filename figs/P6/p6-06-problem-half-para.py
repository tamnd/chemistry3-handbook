"""P6, Chapter 6, fig:oph-half-para. Exercise: two gases that rested at two temperatures."""

from _p6_06 import FACTOR, FULL, GREY, STORE, curve, graph, mixed, page, share

from chb.figlib import figure

RESTED = (298.15, 77.36)


@figure("p6-06-problem-half-para", size=(FULL, 3.1), kind="graph",
        alt="Heat of two gases from 0 to 350 kelvin on a grid. The lower, solid line: 0.21 at 100, 0.55 at 150, 0.77 at 200. The higher, "
            "dashed line: 0.38 at 100, 0.84 at 150, 0.98 at 200. Above 300 kelvin they are nearly one line.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.5, 1.35, 12.9, 7.0), (0, 350), (0, 1.2), [0, 50, 100, 150, 200, 250, 300, 350], [0, 0.2, 0.4, 0.6, 0.8, 1, 1.2],
              "$T$ / K", r"$C_\mathrm{rot}\,/\,R$")
    for t in range(50, 350, 50):
        c.segment(g(t, 0), g(t, 1.2), color=GREY, width=0.3)
    for i in range(1, 12):
        c.segment(g(0, i / 10), g(350, i / 10), color=GREY, width=0.3 if i != 10 else 0.8)
    for t, color, dash in ((RESTED[0], STORE, None), (RESTED[1], FACTOR, "dashed")):
        curve(c, g, lambda x, p=share(t): mixed(x, p), 6, 350, color, dash=dash, width=2.0)
    assert [round(mixed(t, share(RESTED[1])), 2) for t in (100, 150, 200)] == [0.39, 0.84, 0.98]
