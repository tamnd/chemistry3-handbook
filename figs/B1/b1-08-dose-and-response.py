"""B1, Chapter 8, fig:mmk-dose. The substrate doubles at a tenth of K_M, at K_M and at ten times K_M; both axes in powers of ten."""

import math

from _b1 import PROTEIN, page
from _b1_08 import dot, law, say
from chb.figlib import FULL, figure

X, Y = (-1.5, 1.8), (-1.6, 0.25)


@figure("b1-08-dose-and-response", size=(FULL, 3.0), kind="graph",
        alt="The curve of the law on two scales of powers of ten: a slanted line at first, then a bend, then a level line. At 0.1, 1 and 10 times K M an arrow of the same length goes to the right, and the arrow upwards "
            "from its end is long, short and nearly nothing, with factors 1.83, 1.33 and 1.05.")
def draw(c):
    page(c, FULL, 3.0)
    x0, y0, w, h = 1.6, 1.35, 11.1, 5.35

    def at(s, r):
        return x0 + w * (math.log10(s) - X[0]) / (X[1] - X[0]), y0 + h * (math.log10(r) - Y[0]) / (Y[1] - Y[0])
    for s in (0.1, 1, 10):
        c.segment((at(s, 1)[0], y0), (at(s, 1)[0], y0 + h), color="light", width=0.7)
        c.text((at(s, 1)[0], y0), f"{s:g}", pos="below", gap=4)
    for r in (0.1, 1):
        c.segment((x0, at(1, r)[1]), (x0 + w, at(1, r)[1]), color="light", width=0.7)
        say(c, (x0, at(1, r)[1]), rf"{100 * r:.0f}\%", "left")
    c.path([(x0, y0 + h), (x0, y0), (x0 + w, y0)], width=1.0)
    marks = [10 ** (X[0] + (X[1] - X[0]) * k / 150) for k in range(151)]
    c.path([at(s, law(s)) for s in marks if math.log10(law(s)) > Y[0]], color=PROTEIN, width=2.2)
    for s, factor in ((0.1, 1.83), (1, 1.33), (10, 1.05)):
        up = law(2 * s) / law(s)
        assert abs(up - factor) < 0.005
        p, q, e = at(s, law(s)), at(2 * s, law(s)), at(2 * s, law(2 * s))
        c.arrow(p, q, width=1.3)
        if s < 10:
            c.arrow(q, e, width=1.3)
        else:
            c.segment(q, e, width=1.3)
        dot(c, p, "ink", 0.09)
        dot(c, e, "ink", 0.09)
        c.text(((p[0] + q[0]) / 2, p[1]), r"$\times 2$", pos="below", gap=4)
        c.text((q[0], (q[1] + e[1]) / 2 - (0.0 if s < 10 else 0.1)), rf"$\times {factor:.2f}$", pos="right", gap=5)
    say(c, (x0 + w / 2, 0.45), r"substrate, in multiples of $K_\mathrm{M}$", "center", "mutedtext")
    say(c, (x0, y0 + h + 0.35), r"rate, in percent of $r_\mathrm{max}$", "right", "mutedtext", gap=0)
