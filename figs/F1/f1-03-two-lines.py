"""F1, Chapter 3, fig:bal-two-lines. One propane and three carbon dioxide are fixed: hydrogen and oxygen are two lines, and they meet once."""

from _f1_03 import BLUE, FLAME, RED, check

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

check(FLAME, (-1, -5, 3, 4), ("C", "H", "O"))
assert 2 * 5 == 2 * 3 + 4 and 8 == 2 * 4


@figure("f1-03-two-lines", size=(FULL, 2.5), kind="graph",
        alt="A graph of the molecules of water against the molecules of oxygen, for one propane and three carbon dioxide. The hydrogen is right on the "
            "level line at 4. The oxygen is right on a line that climbs by 2 for each molecule of oxygen from 0 at 3. They meet at 5 and 4.")
def two_lines(c):
    f = pl.Frame(c, (0, 8), (0, 8), box=(0, 0, 10.5, 6.9))
    f.axes(r"\mathrm{O_2}", r"\mathrm{H_2O}", "", "", xticks=range(0, 9), yticks=range(0, 9, 2), over=0.25)
    c.segment(f(0, 4), f(8, 4), color=BLUE, width=1.7)
    c.segment(f(3, 0), f(7, 8), color=RED, width=1.7)
    c.circle(f(5, 4), 0.2, fill="ink", color="ink")
    c.text(f(0.3, 4), "the hydrogen is right", pos="above right", gap=4, color=BLUE)
    c.text(f(6.2, 6.4), "the oxygen is right", pos="right", gap=8, color=RED)
    c.text(f(5, 4), "5 and 4: both", pos="below right", gap=8)
    c.view(-1.1, 17.0, -1.1, 7.8)
