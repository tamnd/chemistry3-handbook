"""P2, Chapter 1, fig:eqp-problem-two-pans. A wrong equation for burning methane, on the two pans of a balance."""

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

ALT = ("A balance with a beam. On the left pan are one molecule of methane and one of oxygen, on the right pan one of "
       "carbon dioxide and one of water. The right side hangs lower.")
LEFT, RIGHT = {"CH4": 1, "O2": 1}, {"CO2": 1, "H2O": 1}
COUNT = [{e: sum(n * ch.atoms_of(s).get(e, 0) for s, n in side.items()) for e in "CHO"} for side in (LEFT, RIGHT)]
assert COUNT == [{"C": 1, "H": 4, "O": 2}, {"C": 1, "H": 2, "O": 3}]                                 # wrong on purpose


@figure("p2-01-problem-two-pans", size=(WIDE, 2.05), alt=ALT, kind="particles")
def problem_two_pans(c):
    arm, drop = 3.6, 0.35
    c.path([(-0.9, -2.6), (0.9, -2.6), (0.12, 1.6), (-0.12, 1.6)], closed=True, width=0.8, fill="white")
    c.segment((-arm, 1.6 + drop), (arm, 1.6 - drop), width=2.2)
    c.circle((0, 1.6), 0.13, fill="ink")
    for x, y, side in ((-arm, 1.6 + drop, LEFT), (arm, 1.6 - drop, RIGHT)):
        pan = y - 3.0
        for dx in (-2.3, 2.3):
            c.segment((x, y), (x + dx, pan), color="muted", width=0.7)
        c.segment((x - 2.6, pan), (x + 2.6, pan), width=1.8)
        for s, dx in zip(side, (-0.85, 0.95), strict=True):
            ch.molecule(c, (x + dx, pan + 0.72), s, r=0.33)
        c.label((x, pan - 0.45), ch.terms(side), pos="center")
