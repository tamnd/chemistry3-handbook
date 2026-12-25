"""I2, Chapter 7, fig:hmp-error-holds. Manganese with six water has no stabilization at all and holds its water."""

from _i2_07 import BETWEEN, HUE, WRONG, bar, page, panel, say
from _i2_complex import octahedron
from chb.figlib import FULL, figure


@figure("i2-07-error-holds-the-complex", size=(FULL, 2.65), aspect="auto", kind="drawing",
        alt="Left, manganese two plus with six water. Middle, two bars from zero: the heat given out, 2740 kJ/mol, and the stabilization, 0. Right, the sentence the crystal field holds the ligands, struck out.")
def error_holds_the_complex(c):
    page(c, FULL, 2.65)
    octahedron(c, 2.2, 3.5, "Mn", ["H2O"] * 6, s=1.55, r=0.42)
    c.label((3.95, 5.4), "2+", pos="center", gap=0)
    say(c, 2.2, 0.75, "five electrons, five places", small=True)
    say(c, 4.8, 5.0, "heat given out in water", pos="right")
    bar(c, 4.8, 8.6, 4.0, 4.6, HUE["Mn"], 0.35)
    say(c, 8.75, 4.3, "2740 kJ/mol", pos="right", bold=True)
    say(c, 4.8, 3.0, "stabilization", pos="right")
    c.segment((4.8, 2.0), (4.8, 2.6), color=BETWEEN, width=2.4)
    say(c, 4.95, 2.3, "0", pos="right", bold=True, hue=BETWEEN)
    panel(c, 8.6, 0.55, 13.3, 2.05, hue=WRONG, width=1.3)
    say(c, 10.95, 1.65, "The crystal field")
    say(c, 10.95, 1.05, "holds the ligands.")
    c.segment((8.85, 0.75), (13.05, 1.9), color=WRONG, width=1.8)
