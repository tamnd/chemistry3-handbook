"""I2, Chapter 1, fig:wer-misleads. Cs3CoCl5: five chlorides on one cobalt, or four and one by itself."""

import math

from _i2_01 import page, panel
from _i2_complex import ball, brackets, centre, free, plain, tetrahedron

from chb.figlib import FULL, figure

COLOURS = "real"
CS = "#7E22CE"


def caesium(c, p):
    c.circle(p, 0.42, fill="#F3E8FF", color=CS, width=1.0)
    c.label(p, r"\mathrm{Cs}^{+}", pos="center", size="footnotesize", tick=True, gap=0)


@figure("i2-01-formula-misleads", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left, marked wrong: a cobalt with five chlorine round it and three caesium ions. Right, marked measured: a cobalt with four chlorine "
            "in brackets with the charge 2 minus, 226.8 pm, and beside it a fifth chloride by itself among three caesium ions.")
def formula_misleads(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.1, 6.1, 6.5)
    panel(c, 6.35, 0.1, 13.36, 6.5)
    c.text((0.35, 6.05), r"\textbf{wrong:} read from the formula", pos="right", gap=0, color="#BE123C")
    c.text((6.6, 6.05), r"\textbf{measured:} in the crystal", pos="right", gap=0, color="#15803D")
    o = (2.55, 3.2)
    for k in range(5):
        a = math.pi / 2 + 2 * math.pi * k / 5
        p = (o[0] + 1.45 * math.cos(a), o[1] + 1.45 * math.sin(a))
        plain(c, o, p, 0.36, 0.36)
        ball(c, p, "Cl", r=0.36)
    centre(c, o, "Co", 0.36)
    for p in ((5.3, 4.6), (5.3, 3.2), (5.3, 1.8)):
        caesium(c, p)
    c.text((3.1, 0.65), "five on one cobalt?", gap=0)
    o = (8.6, 3.2)
    tetrahedron(c, *o, "Co", ["Cl"] * 4, s=1.35, r=0.36, m=0.36)
    brackets(c, *o, "2-", w=1.75, h=1.85)
    free(c, (12.0, 3.2), "Cl", "-", r=0.38)
    for p in ((11.55, 4.6), (12.75, 4.6), (12.0, 1.75)):
        caesium(c, p)
    c.text((8.6, 0.65), "four, at 226.8 pm", gap=0)
    c.text((12.0, 0.65), "the fifth, by itself", gap=0)
