"""F1, Chapter 2, fig:lgs-prob-solvent. The scale of pH in water, and the empty scale of the solvent S for the problem."""

from _f1_02 import BLUE, GREEN, RED

from chb.figlib import FULL, figure


@figure("f1-02-prob-solvent", size=(FULL, 1.8), kind="graph",
        alt="Two rulers of pH that begin at 0. The one for water ends at 14, with the pure solvent in the middle at 7. The one for the solvent S "
            "has no numbers after 0. Its middle and its end carry question marks, and it is longer.")
def prob_solvent(c):
    x0, unit = 3.6, 0.5
    for y, name, end, colour in ((5.0, "water", 14, BLUE), (1.6, "solvent S", 30, GREEN)):
        c.text((0, y), name, pos="right", gap=0, color=colour)
        c.segment((x0, y), (x0 + unit * end, y), color=colour, width=1.2)
        for k in range(end + 1) if end == 14 else (0, 15, 30):
            c.tick((x0 + unit * k, y), (0, 1), length=6 if k in (0, end / 2, end) else 3, color=colour, width=0.9 if k in (0, end / 2, end) else 0.5)
        known = end == 14
        for k in (0, end // 2, end):
            c.text((x0 + unit * k, y - 0.25), str(k) if known or k == 0 else "?", pos="below", gap=4)
        c.points([(x0 + unit * end / 2, y)], color=RED, r=3.2)
        c.text((x0 + unit * end / 2, y), "pure", pos="above", gap=6, color=RED)
