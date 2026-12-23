"""S15, Chapter 6, fig:lou-four-to-balance. Four equations with empty places, and their molecules."""

from _s15 import page, table
from _s15_06 import eq, mol, parse, wide

from chb.figlib import FULL, figure

LINES = ("_ H2 + _ Cl2 -> _ HCl", "_ N2 + _ H2 -> _ NH3", "_ CH4 + _ O2 -> _ CO2 + _ H2O", "_ Mg + _ O2 -> _ MgO")
DONE = ("H2 + Cl2 -> 2 HCl", "N2 + 3 H2 -> 2 NH3", "CH4 + 2 O2 -> CO2 + 2 H2O", "2 Mg + O2 -> 2 MgO")
for t in DONE:
    eq(t)                                         # each has its numbers


def balls(text):
    """One particle of each formula, side by side."""
    names = [s for side in parse(text) for _, s in side]

    def draw(c, x, y):
        w = [wide(s, 0.24) for s in names]
        u = x - (sum(w) + 0.35 * (len(w) - 1)) / 2
        for s, v in zip(names, w, strict=True):
            mol(c, u + v / 2, y, s, 0.24)
            u += v + 0.35
    return draw


@figure("s15-06-four-to-balance", size=(FULL, 2.15), kind="drawing",
        alt="Four lines with an empty place in front of each formula. 1: H2 plus Cl2 to HCl. 2: N2 plus H2 to NH3. 3: CH4 plus O2 to CO2 plus H2O. 4: Mg plus O2 to MgO. Beside each line one ball picture of each formula.")
def f(c):
    page(c, FULL, 2.15)
    table(c, 0.2, 5.3, (0.9, 7.3, 4.9), [[f"({k + 1})", f"${eq(t, check=False)}$", balls(t)] for k, t in enumerate(LINES)], heads=("", "fill in the numbers", "one of each"),
          high=1.13, head=0.6)
