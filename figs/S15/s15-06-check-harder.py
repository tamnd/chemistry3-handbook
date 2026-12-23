"""S15, Chapter 6, fig:lou-check-harder. Two equations with empty places for the check."""

from _s15 import page, table
from _s15_06 import eq

from chb.figlib import FULL, figure

LINES = ("_ Fe2O3 + _ CO -> _ Fe + _ CO2", "_ C6H12O6 + _ O2 -> _ CO2 + _ H2O")
eq("Fe2O3 + 3 CO -> 2 Fe + 3 CO2")
eq("C6H12O6 + 6 O2 -> 6 CO2 + 6 H2O")


@figure("s15-06-check-harder", size=(FULL, 1.0), kind="drawing",
        alt="Two lines with an empty place in front of each formula. 1, iron from ore: Fe2O3 plus CO to Fe plus CO2. 2, energy from sugar: C6H12O6 plus O2 to CO2 plus H2O.")
def f(c):
    page(c, FULL, 1.0)
    table(c, 0.2, 2.4, (0.8, 3.7, 8.6), [[f"({k + 1})", w, f"${eq(t, check=False)}$"] for k, (w, t) in enumerate(zip(("iron from ore", "energy from sugar"), LINES, strict=True))], high=1.08)
