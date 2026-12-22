"""P2, Chapter 1, fig:eqp-solution-methane-box. The box after methane burned with too little oxygen."""

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ALT = ("Two boxes. Before: three molecules of methane and four of oxygen. After: two molecules of carbon dioxide, four of "
       "water and one of methane.")
BEFORE = {"CH4": 3, "O2": 4}
AFTER = ch.react(BEFORE, {"CH4": 1, "O2": 2}, {"CO2": 1, "H2O": 2})
assert AFTER == {"CH4": 1, "CO2": 2, "H2O": 4}


@figure("p2-01-solution-methane-box", size=(WIDE, 2.0), alt=ALT, kind="particles")
def solution_methane_box(c):
    for x, words, contents, seed in ((0, "before", BEFORE, 8), (6.9, "after", AFTER, 5)):
        ch.fill(c, ch.box(c, x, 0, x + 5.2, 4.0), contents, r=0.32, seed=seed, gap=0.35)
        c.text((x + 2.6, 4.4), words)
    c.arrow((5.45, 2.0), (6.65, 2.0), width=1.2)
