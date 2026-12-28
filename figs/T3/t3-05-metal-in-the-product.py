"""T3, Chapter 5, fig:cbr-metal-in-product. How much palladium is in the product before and after it is taken out."""

from _t3 import GONE, MASS, STRUT, page, says, words
from _t3_05 import CRUMB, Paper, bar, beside

from chb.figlib import figure


@figure("t3-05-metal-in-the-product", size=(5.3, 2.4), kind="graph", aspect="auto",
     alt="Three bars on a scale with steps of ten. All of the metal stays: 709 parts in a million. 90 percent taken out: 71. 99 percent taken out: 7. A dashed line at 10 parts is the limit for a medicine, and only the last bar ends before it.")
def dust(c):
    page(c, 5.3, 2.4)
    p = Paper(c, (3.6, 12.4), (1.35, 4.9), (1, 1000), (3, 0), True)
    p.bottom((1, 10, 100, 1000), "parts of palladium in a million", grid=True)
    for i, (t, v) in enumerate((("all of it stays", 1), ("90 percent out", 0.1), ("99 percent out", 0.01))):
        ppm = 1000 * CRUMB * v
        a, b = p.at(1, i + 0.5), p.at(ppm, i + 0.5)
        bar(c, a[0], a[1] - 0.3, b[0] - a[0], 0.6, MASS)
        c.text((a[0] - 0.15, a[1]), STRUT + t, pos="left", gap=0)
        beside(c, b, f"{ppm:.0f}", "right", 0.15)
    q = p.at(10, 0)[0]
    c.segment((q, 1.35), (q, 5.0), color=GONE, width=1.4, dash="dashed")
    words(c, q, 5.25, "limit 10", colour=GONE)
    says(c, 13.2, 5.75, "computed for 1000 turns")
