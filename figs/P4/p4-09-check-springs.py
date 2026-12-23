"""P4, Chapter 9, fig:alo-check-springs. Three molecules with about equal thresholds; the figure does not say which centre is where."""

from _p4_09 import COOL, FULL, INK, SMALL, card, math, np, page, pl, text, tint

from chb.figlib import figure

H = 2.5
SHAPES = {"P": [(0, 0), (0.55, 0.35), (1.1, 0), (1.65, 0.35), (2.2, 0)], "Q": [(0, 0), (0.6, 0.35), (1.2, 0)],
          "R": [(0, 0.9), (0.5, 1.25), (1.0, 0.9), (1.5, 1.25), (2.0, 0.9), (2.5, 1.25), (0.5, 1.85), (1.5, 1.85), (1.0, 0.25), (2.0, 0.25), (0.45, -0.1), (2.5, -0.1)]}
JOINS = {"P": [(0, 1), (1, 2), (2, 3), (3, 4)], "Q": [(0, 1), (1, 2)], "R": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (1, 6), (3, 7), (2, 8), (4, 9), (8, 10), (9, 11)]}


@figure("p4-09-check-springs", size=(FULL, H), kind="drawing",
        alt="Three molecules P, Q and R, drawn as balls with springs. P has 5 atoms, Q has 3 atoms and R has 12 atoms. Under each stands a threshold: 200, 210 and 205 kilojoules per mole.")
def check(c):
    page(c, FULL, H)
    for x, name, e in ((2.3, "P", 200), (6.7, "Q", 210), (11.1, "R", 205)):
        card(c, x - 2.05, 0.3, x + 2.05, 6.0)
        text(c, x, 5.6, name, INK)
        pts = np.array(SHAPES[name], float) * 1.25
        pts += np.array([x, 3.2]) - (pts.min(0) + pts.max(0)) / 2
        for i, j in JOINS[name]:
            pl.spring(c, pts[i], pts[j], 3, 0.16, 0.12, color=COOL)
        for q in pts:
            c.circle(q, 0.17, n=40, color=COOL, fill=tint(COOL, 0.6), width=1.0)
        c.label((x, 0.75), rf"E_0 = {e}\,\mathrm{{kJ/mol}}", pos="center", size=SMALL)
    assert math
