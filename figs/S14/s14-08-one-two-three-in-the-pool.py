"""S14, Chapter 8, fig:met-one-two-three. Seven cores of sodium, magnesium and aluminium with their pools, distances to scale."""

import math

from _s14_08 import FILL, POOL, STRUT, around, core, electron, metals, page, spread

from chb.figlib import FULL, figure

U, SCALE = 1.6605e-24, 0.0044                                    # g, and cm on the page for 1 pm
MASS = {"Na": 22.99, "Mg": 24.305, "Al": 26.98}


def nearest(symbol):
    """The distance in pm of two neighbours, from the density: two atoms in the cube of Na, close packing for Mg and Al."""
    rho = next(float(r["density_g_per_cm3"]) for r in metals() if r["symbol"] == symbol)
    room = 1e30 * MASS[symbol] * U / rho                          # pm3 for one atom
    return (2 * room) ** (1 / 3) * math.sqrt(3) / 2 if symbol == "Na" else (math.sqrt(2) * room) ** (1 / 3)


@figure("s14-08-one-two-three-in-the-pool", size=(FULL, 2.4), kind="particles",
        alt="Three round pieces of metal with seven red cores each. Sodium: cores with 1+ and 7 electrons, far apart. Magnesium: cores with 2+ and 14 electrons, closer. "
            "Aluminium: cores with 3+ and 21 electrons, closest.")
def one_two_three_in_the_pool(c):
    page(c, FULL, 2.4)
    for k, (symbol, name) in enumerate((("Na", "sodium"), ("Mg", "magnesium"), ("Al", "aluminium"))):
        q, x, y, d = k + 1, (2.3, 7.0, 11.3)[k], 3.55, SCALE * nearest(symbol)
        cores, big = around(x, y, d), d + 0.5
        c.circle((x, y), big, fill=POOL, color=None, layer=FILL)
        for p in spread(7 * q, (x - big, y - big, x + big, y + big), cores, 0.28, 0.09, seed=3 + k, gap=0.08, inside=lambda p, o=(x, y), b=big: math.dist(p, o) < b - 0.14):
            electron(c, *p, 0.09)
        for p in cores:
            core(c, p, q, 0.28)
        c.text((x, 0.95), STRUT + name)
        c.text((x, 0.42), STRUT + f"{7 * q} electrons")
