"""P1, Chapter 3, fig:lim-methane-box. Methane with too little oxygen: what is left has a grey ring."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"

LEFT, RIGHT = {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2}
BEFORE = {"CH4": 4, "O2": 6}
AFTER = ch.react(BEFORE, LEFT, RIGHT)
assert AFTER == {"CH4": 1, "CO2": 3, "H2O": 6}

ALT = ("Two boxes. Before: four molecules of methane and six of oxygen. After: three molecules of carbon dioxide, six of "
       "water and one of methane, which is left over.")


@figure("p1-03-methane-box", size=(FULL, 2.15), panels=2, alt=ALT, kind="particles")
def methane_box(a, b):
    for c, contents, words, seed in ((a, BEFORE, "before", 3), (b, AFTER, "after", 12)):
        ch.fill(c, ch.box(c, 0, 0, 10, 5.8), contents, r=0.46, seed=seed)
        c.caption = words + ": " + ", ".join(f"{n} ${ch.tex(s)}$" for s, n in contents.items())
