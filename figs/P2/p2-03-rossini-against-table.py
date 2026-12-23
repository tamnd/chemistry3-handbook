"""P2, Chapter 3, fig:hea-rossini-against-table. The result of 1931 in the joule of today, with two factors, and the table."""

from _p2_03 import HEAT_OUT, SYSTEM, hf

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

OWN, FIRST, LATER = 285775, 1.0004, 1.000165           # Rossini 1931; NBS Circular 459 of 1947
TABLE = round(-1000 * hf("H2O(l)"))
ROWS = [("1931, joule of the laboratory", OWN, "muted"), ("1931, factor of 1931", round(OWN * FIRST), HEAT_OUT),
        ("1931, factor of 1947", round(OWN * LATER), SYSTEM), ("table of this volume", TABLE, "ink")]
assert [v for _, v, _ in ROWS] == [285775, 285889, 285822, 285830]


@figure("p2-03-rossini-against-table", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="A number line from 285,720 to 285,940 joules with four values, each with a bar of plus and minus 40. The "
            "result of 1931 is 285,775 in its own joule. With the factor of 1931 it is 285,889, and its bar touches that of "
            "the table. With the factor of 1947 it is 285,822 and lies almost on the value of the table, 285,830.")
def rossini_against_table(c):
    f = pl.Frame(c, (285720, 285940), (0, 4.6), box=(4.2, 0, 9.0, 4.4))
    f.axes(r"\mathrm{heat\ of\ 1\ mol}", "", "J", xticks=range(285720, 285941, 40),
           xticklabels=[rf"285{{,}}{x - 285000}" for x in range(285720, 285941, 40)], yticks=[], over=(0.3, 0.01))
    c.segment(f(TABLE, 0), f(TABLE, 4.4), color="ink", width=0.7, dash="dashed")
    for i, (words, v, colour) in enumerate(ROWS):
        y = 3.9 - i
        c.segment(f(v - 40, y), f(v + 40, y), color=colour, width=1.3)
        for s in (-40, 40):
            p = f(v + s, y)
            c.segment((p[0], p[1] - 0.12), (p[0], p[1] + 0.12), color=colour, width=1.0)
        c.point(f(v, y), color=colour, r=2.8)
        c.text((3.9, f(v, y)[1]), words, pos="left", gap=0)
