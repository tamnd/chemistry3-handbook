"""P7, Chapter 5, fig:nst-ladder-that-moves. The rung of silver against the rung of two irons."""

from _p7 import page
from _p7_05 import AG, IRON, TEN, graph, powers, say

from chb.figlib import FULL, MARK, figure

CROSS = (IRON - AG) / TEN
assert round(10**CROSS, 2) == 0.32


@figure("p7-05-ladder-that-moves", size=(FULL, 2.8), kind="graph",
        alt="Potential against the activity of silver ions from 0.001 to 1, in powers of ten. The line of silver rises from 0.62 to 0.80 volts. The line of the two irons is level at 0.77. "
            "They cross at 0.32. Left of it silver metal dissolves, and right of it silver metal grows.")
def ladder(c):
    page(c, FULL, 2.8)
    ks = (-3, -2, -1, 0)
    f = graph(c, (-3, 0), (0.6, 0.85), (1.6, 1.3, 10.4, 6.2), ks, (0.6, 0.65, 0.7, 0.75, 0.8, 0.85), "activity of the silver ions", "potential, V", xl=powers(ks),
              yl=["0.60", "0.65", "0.70", "0.75", "0.80", "0.85"])
    f.curve(([-3, 0], [(AG - 3 * TEN) / 1000, AG / 1000]), width=1.8)
    f.curve(([-3, 0], [IRON / 1000] * 2), width=1.5, dash="dashed", color="ink")
    c.segment(f(CROSS, 0.6), f(CROSS, 0.85), width=0.7, dash="dotted")
    c.circle(f(CROSS, IRON / 1000), 0.1, color="accent", fill="accent", layer=MARK)
    c.text(f(0, AG / 1000), r"$\mathrm{Ag^+/Ag}$", pos="right", gap=4, color="accent")
    c.text(f(0, IRON / 1000), r"$\mathrm{Fe^{3+}/Fe^{2+}}$", pos="right", gap=4)
    say(c, f(-1.8, 0.82), "silver dissolves", pos="center", gap=0)
    say(c, f(CROSS / 2, 0.66), "silver", pos="center", gap=0)
    say(c, f(CROSS / 2, 0.638), "grows", pos="center", gap=0)
