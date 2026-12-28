"""T3, Chapter 4, fig:svt-blend. The line of all blends of two liquids, and the place on it that is nearest to the solid."""

from _t3 import MASS, ROUND, page, says
from _t3_04 import FAR, LIQUIDS, REACH, SOLID, beside, blend, distance, dot, ring, sheet

from chb.figlib import figure


@figure("t3-04-blend-between-two", size=(5.3, 3.3), kind="graph", aspect="auto",
     alt="The same sheet. A line runs from ethyl acetate at the lower left to ethanol at the upper right, with marks at each fifth part. Both ends lie outside the circle round the solid. The nearest place on the line, 58 to 42, lies deep inside it.")
def blends(c):
    page(c, 5.3, 3.3)
    p = sheet(c, 1.2, 1.6, (0, 25), (0, 15), 0.4)
    u, v = SOLID[2], SOLID[1]
    ring(c, p, REACH)(u, v)
    a, b = LIQUIDS["ethyl acetate"].place, LIQUIDS["ethanol"].place
    c.segment(p.at(a[2], a[1]), p.at(b[2], b[1]), color=MASS, width=1.6)
    for k in range(1, 5):
        m = blend(ethyl_acetate=100 - 20 * k, ethanol=20 * k)
        q = p.at(m[2], m[1])
        c.segment((q[0] + 0.03, q[1] - 0.09), (q[0] - 0.03, q[1] + 0.09), color=MASS, width=1.2)
    share, best = min((round(distance(blend(ethyl_acetate=s, ethanol=100 - s), SOLID), 6), s) for s in range(1, 100))[::-1]
    assert share == 58 and round(best, 1) == 1.3, (share, best)
    m = blend(ethyl_acetate=share, ethanol=100 - share)
    c.segment(p.at(u, v), p.at(m[2], m[1]), color="ink", width=0.9, dash="dotted")
    dot(c, p.at(u, v), "square", ROUND, 0.12)
    beside(c, p.at(u, v), "solid", "above", 0.18, color=ROUND)
    dot(c, p.at(m[2], m[1]), "dot", MASS, 0.12)
    beside(c, p.at(m[2], m[1]), "58 : 42", "below", 0.2)
    for name, at, pos in (("ethyl acetate", a, "left"), ("ethanol", b, "above")):
        dot(c, p.at(at[2], at[1]), "ring", MASS, 0.1)
        beside(c, p.at(at[2], at[1]), f"{name}, {FAR[name]:.1f}", pos)
    says(c, 13.2, 7.9, "computed from the table")
