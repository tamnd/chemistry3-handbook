"""F1, Chapter 3, fig:bal-heat-steps. The heats of the example as a staircase: carbon, carbon monoxide, carbon dioxide."""

from fractions import Fraction as F

from _f1_03 import BLUE, GREEN, RED, check

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

BURN_C, BURN_CO = -393.5, -283.0
FIRST = BURN_C - BURN_CO
assert f"{FIRST:.1f}" == "-110.5"
S = ("C", "O2", "CO", "CO2")
whole, second = check(S, (-1, -1, 0, 1), ("C", "O")), check(S, (0, F(-1, 2), -1, 1), ("C", "O"))
check(S, [a - b for a, b in zip(whole, second, strict=True)], ("C", "O"))


@figure("f1-03-heat-steps", size=(FULL, 2.6), kind="energy-profile",
        alt="Three levels. Carbon and oxygen at 0, carbon monoxide with half an oxygen at -110.5, carbon dioxide at -393.5 kilojoule per mole. One arrow goes "
            "from the first level to the last, -393.5. Two arrows go by the middle level, -110.5 and -283.0.")
def heat_steps(c):
    f = pl.Frame(c, (0, 15.2), (-430, 40), box=(0, 0, 16, 7.2))
    f.axes("", "heat", "", "kJ/mol", xticks=(), yticks=(-400, -300, -200, -100, 0), over=0.25)
    levels = ((0, 0.8, 15.2, r"\mathrm{C} + \mathrm{O_2}"), (FIRST, 6.6, 15.2, r"\mathrm{CO} + \tfrac12\,\mathrm{O_2}"), (BURN_C, 0.8, 15.2, r"\mathrm{CO_2}"))
    for y, a, b, name in levels:
        c.segment(f(a, y), f(b, y), color="ink", width=2.0)
        c.label(f(b, y), name, pos="right", gap=6)
    for x, a, b, col, word in ((3.0, 0, BURN_C, BLUE, "-393.5"), (9.5, 0, FIRST, RED, r"-393.5 - (-283.0) = -110.5"), (9.5, FIRST, BURN_C, GREEN, "-283.0")):
        c.arrow(f(x, a), f(x, b), color=col, width=1.8)
        c.label(f(x, (a + b) / 2 + (-48 if x < 5 else 0)), word, pos="right", gap=6, color=col)
    c.view(-1.8, 19.2, -0.2, 8.1)
