"""S15, Chapter 2, fig:doz-small-amounts. A mole, a millimole and a micromole of water."""

import math

from _s15 import MARK, WATER, page, table
from _s15_02 import N_A, sci

from chb.figlib import figure, tint

SIZE = (5.0, 2.0)


def across(n):
    """The width in cm of a ball of water with n moles of molecules, 18.02 g/mol and 1.00 g/cm3."""
    return (6 * n * 18.02 / math.pi) ** (1 / 3)


assert [round(across(n) * f, 2) for n, f in ((1, 1), (1e-3, 10), (1e-6, 100))] == [3.25, 3.25, 3.25]
R = {1: 0.62, 1e-3: 0.062, 1e-6: 0.02}


def ball(r, t):
    def cell(c, x, y):
        c.circle((x - 1.0, y), r, color=WATER, width=0.6, fill=tint(WATER, 0.6))
        c.text((x - 0.1, y), r"\strut " + t, pos="right", gap=0)
    return cell


@figure("s15-02-small-amounts", size=SIZE, kind="drawing",
        alt="A table with three rows. A mole, 1 mol, is 6.02 times ten to the 23 things, and as water it is a ball 3.3 cm wide. A millimole, 1 mmol, is 6.02 times ten to the 20 things, "
            "and as water a drop 3.3 mm wide. A micromole, 1 µmol, is 6.02 times ten to the 17 things, and as water a droplet 0.33 mm wide.")
def small(c):
    page(c, *SIZE)
    table(c, 0.05, 5.0, (2.6, 2.4, 3.3, 4.25),
          [("mole", "1 mol", f"${sci(N_A)}$", ball(R[1], "3.3 cm wide")),
           ("millimole", "1 mmol", f"${sci(N_A * 1e-3)}$", ball(R[1e-3], "3.3 mm wide")),
           ("micromole", "1 µmol", f"${sci(N_A * 1e-6)}$", ball(R[1e-6], "0.33 mm wide"))],
          heads=("word", "sign", "number of things", "as a ball of water"), high=(1.45, 1.2, 1.2), head=0.65, colours=(MARK, None, None))
