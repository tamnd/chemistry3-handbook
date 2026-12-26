"""O3, Chapter 11, fig:ipr-field-of-a-solvent. Two single charges at one distance in five surroundings; the spring is thinner where the permittivity is larger."""

from _o3_11 import INKS, LIQUIDS, STRUT, ion, math, np, page
from chb.figlib import FULL, figure


@figure("o3-11-field-of-a-solvent", size=(FULL, 2.5), kind="drawing",
        alt="Five rows with a cation and an anion at the same distance, joined by a spring. In empty space, with the number 1, the spring is thick. In acetic acid, 6.25, ethanol, 24.3, methanol, 32.7, and water, 78.4, it gets thinner and thinner.")
def views(c):
    page(c, FULL, 2.5)
    c.text((11.9, 6.0), STRUT + "the pull is", color="mutedtext")
    c.text((2.0, 6.0), STRUT + "in", color="mutedtext")
    for k, (name, eps) in enumerate((("empty space", 1), *((n, LIQUIDS[n][0]) for n in ("acetic acid", "ethanol", "methanol", "water")))):
        y = 5.15 - 1.07 * k
        c.text((2.0, y + 0.02), STRUT + name)
        xs = np.linspace(4.55, 9.05, 260)
        c.path([(x, y + 0.24 * math.sin(2 * math.pi * 11 * (x - 4.55) / 4.5)) for x in xs], color=INKS[0], width=max(0.35, 3.6 * eps ** -0.52))
        ion(c, 4.2, y, "+", 1, 0.35)
        ion(c, 9.4, y, "-", -1, 0.35)
        c.text((11.9, y + 0.02), STRUT + ("1" if eps == 1 else f"1/{eps:.3g}" if eps != 6.25 else "1/6.25"))
