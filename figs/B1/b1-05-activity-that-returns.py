"""B1, Chapter 5, fig:fld-activity. The work of ribonuclease after four treatments, from Anfinsen's lecture."""

from _b1 import PROTEIN, STRUT, page, tint
from _b1_03 import bar, graph
from _b1_05 import HOT
from chb.figlib import FULL, figure

BARS = ((100, ("native",), "100"), (0, ("opened, with", "eight SH"), "0"), (1, ("closed in", "urea"), "about 1"),
        (100, ("then in water with", "a trace of thiol"), "like native"))


@figure("b1-05-activity-that-returns", size=(FULL, 2.95), kind="graph",
        alt="Four bars for the work of ribonuclease in percent of the native protein. Native 100. Opened with eight SH groups 0. Closed in urea about 1. Then in water with a trace of thiol, as much as the native protein. "
            "A dashed line near the bottom marks pure chance, 1 in 105, at 0.95 percent.")
def draw(c):
    page(c, FULL, 2.95)
    at = graph(c, 1.5, 1.65, 11.4, 4.9, (0, 4), (0, 110), (), range(0, 101, 25), "", "work, in percent of the native protein")
    for k, (value, words, number) in enumerate(BARS):
        x, y = at(k + 0.5, 0)
        top = at(0, value)[1]
        if value:
            bar(c, x - 0.75, y, 1.5, top - y, color=PROTEIN, fill=tint(PROTEIN, 0.55))
        c.text((x, max(top, y + (0.12 if value else 0.0))), STRUT + number, pos="above", gap=3)
        for n, w in enumerate(words):
            c.text((x, 1.25 - 0.42 * n), STRUT + w)
    p, q = at(0, 100 / 105), at(4, 100 / 105)
    c.segment(p, q, color=HOT, width=1.2, dash="dashed")
    c.text((at(1.5, 0)[0], 3.55), STRUT + "pure chance: 1 in 105", color=HOT)
    c.arrow((at(1.5, 0)[0], 3.3), (at(1.5, 0)[0] + 0.55, p[1] + 0.06), color=HOT, width=0.8)
