"""M1, Chapter 14: the number average of a PET after 0 to 4 rounds in an extruder."""

from _m1_14 import ONE, dot, graph, page, rounds, says, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-four-rounds", size=(FULL, H), aspect="auto", kind="graph",
        alt="Five points with bars of 2000 up and down. Number average against rounds: 28,200, then 24,300, 23,300, 18,700 and 14,900 grams "
             "per mole.")
def four(c):
    page(c, FULL, H)
    f = graph(c, (-0.3, 4.3), (0, 32), (1.3, 1.25, 12.0, 5.3), (0, 1, 2, 3, 4), (0, 10, 20, 30), "rounds in the extruder", "$M_\\mathrm{n}$ in 1000 g/mol")
    pts = [(r[0], r[1] / 1000) for r in rounds()]
    c.path([f(*p) for p in pts], color="muted", width=0.9, dash="dashed")
    for a, b in pts:
        x, y0, y1 = f(a, b)[0], f(a, b - 2)[1], f(a, b + 2)[1]
        c.segment((x, y0), (x, y1), color=ONE, width=1.0)
        for y in (y0, y1):
            c.segment((x - 0.1, y), (x + 0.1, y), color=ONE, width=1.0)
        dot(c, f(a, b))
        words(c, x + 0.2, f(a, b)[1] + 0.12, f"{1000 * b:,.0f}", ONE, "right")
    says(c, 13.2, 0.3, "measured")
