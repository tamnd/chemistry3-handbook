"""P1, Chapter 8, fig:pul-problem-wrong-bill. The level drawing of a student, with a wrong step."""

from _p1_08 import FIRST, KJ, PULL, PUSH
from _p1_08_take import TAKES

from chb.figlib import WIDE, figure

UP, DOWN = FIRST["Na"] * KJ, TAKES["Cl"] * KJ
assert round(UP) == 496 and round(DOWN) == 349


@figure("p1-08-problem-wrong-bill", size=(WIDE, 2.8), kind="energy-profile",
        alt="A drawing of three levels made by a student. From sodium and chlorine atoms an arrow of 496 goes up to a sodium "
            "ion, an electron and a chlorine atom. From there a second arrow of 349 goes further up to the two ions. The bill "
            "is written as 845 kilojoules for a mole.")
def wrong_bill(c):
    k = 4.6 / 900
    steps = ((0.6, 0, r"\mathrm{Na(g) + Cl(g)}"), (4.0, UP, r"\mathrm{Na^+(g) + e^- + Cl(g)}"), (7.4, UP + DOWN, r"\mathrm{Na^+(g) + Cl^-(g)}"))
    c.arrow((0, 0), (0, k * 960), color="ink", width=0.8)
    c.text((0, k * 960), "energy, kJ/mol", pos="right", gap=5, size="footnotesize")
    for x, e, name in steps:
        c.segment((x, k * e), (x + 2.8, k * e), color="ink", width=1.6)
        c.label((x + 1.4, k * e), name, pos="below" if e else "above", gap=5)
    for x, a, b, col, words in ((3.7, 0, UP, PULL, "496"), (7.1, UP, UP + DOWN, PUSH, "349")):
        c.arrow((x, k * a), (x, k * b), color=col, width=1.8)
        c.text((x, k * (a + b) / 2), words, pos="left", gap=5, color=col)
    c.path([(3.4, 0), (10.6, 0)], color="muted", width=0.6, dash="dashed")
    c.arrow((10.5, 0), (10.5, k * (UP + DOWN)), color="muted", width=0.9)
    c.text((10.5, k * 420), "bill: 845", pos="left", gap=5)
