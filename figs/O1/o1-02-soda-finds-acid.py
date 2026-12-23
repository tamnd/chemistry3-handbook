"""O1, Chapter 2, fig:drw-soda. Five molecules and hydrogencarbonate: on which side does the balance lie?"""

import math

from _o1_02 import KINDS, STRUT, has, light, page, record, skeleton
from _o1_numbers import PKA, constant
from chb.figlib import FULL, figure

H = 2.8
RED = KINDS["acid"].colour
CO2 = "carbon dioxide in water"
FIVE = (("ethanoic-acid", "ethanoic acid", constant("ethanoic acid", CO2), ("acid",)),
        ("cholic-acid", "cholic acid", 10 ** (PKA[CO2][0] - 4.98), ("acid", "alcohol", "alcohol", "alcohol")),
        ("phenol", "phenol", constant("phenol", CO2), ("alcohol",)),
        ("ethanol", "ethanol", constant("ethanol", CO2), ("alcohol",)),
        ("acetone", "propan-2-one", constant("propan-2-one", CO2), ("ketone",)))
X0, X1 = 5.0, 12.9          # the places of 10^-14 and of 10^2


def x(k):
    """The place of a constant on the scale of powers of ten."""
    return X0 + (math.log10(k) + 14) / 16 * (X1 - X0)


@figure("o1-02-soda-finds-acid", size=(FULL, H), aspect="auto", kind="graph",
        alt="A scale of powers of ten for the constant K from ten to the minus 14 to 100, with a line at 1. Ethanoic acid with 39 and cholic acid "
            "with 23 lie to the right of the line. Phenol, ethanol and propan-2-one lie far to the left, down to ten to the minus 13.")
def soda_finds_acid(c):
    page(c, FULL, H)
    top, step = 6.35, 1.08
    c.polygon([(x(1), 1.15), (X1, 1.15), (X1, 6.95), (x(1), 6.95)], fill="#FBE9EE", color=None)
    c.text(((x(1) + X1) / 2, 6.72), STRUT + "gas", color=RED)
    for k, (file, name, value, kinds) in enumerate(FIVE):
        y = top - 0.35 - k * step
        mol = has(record(file), *kinds)
        if file != "cholic-acid":
            light(c, skeleton(c, mol, (0.95, y), bond=0.45), ("acid",), r=0.15)
        else:
            c.text((0.95, y), STRUT + "(69 atoms)", color="mutedtext", size="footnotesize")
        c.text((2.0, y), STRUT + name, pos="right", gap=0)
        c.segment((X0, y), (X1, y), color="light", width=0.6)
        c.segment((x(1), y), (x(value), y), color=RED if value > 1 else "#475569", width=3)
        c.circle((x(value), y), 0.1, n=24, fill=RED if value > 1 else "#475569", color=None)
    c.segment((x(1), 1.15), (x(1), 6.95), color="ink", width=1.0)
    c.segment((X0, 1.15), (X1, 1.15), color="ink", width=0.6)
    for n in range(-14, 3, 2):
        c.segment((x(10.0 ** n), 1.15), (x(10.0 ** n), 1.05), color="ink", width=0.6)
        c.text((x(10.0 ** n), 0.8), "1" if n == 0 else "100" if n == 2 else f"$10^{{{n}}}$", size="small")
    c.text(((X0 + X1) / 2, 0.25), r"$K$ of the step from acid to $\mathrm{CO_2}$")
