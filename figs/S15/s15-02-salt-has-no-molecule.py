"""S15, Chapter 2, fig:doz-salt-has-no-molecule. A layer of the salt crystal, cut into pairs."""

from _s15 import MARK, page

from chb.figlib import chem as ch
from chb.figlib import figure

SIZE = (5.0, 2.3)
NX, NY, A = 8, 4, 1.06
SODIUM, CHLORINE = 102, 181                        # radii in pm, only for the sizes of the balls
IONS = [(i, j, "Na+" if (i + j) % 2 == 0 else "Cl-") for i in range(NX) for j in range(NY)]
assert sum(s == "Na+" for *_, s in IONS) == sum(s == "Cl-" for *_, s in IONS) == NX * NY // 2 == 16


@figure("s15-02-salt-has-no-molecule", size=SIZE, kind="particles",
        alt="A layer of a salt crystal with four rows of eight ions. Small sodium ions and large chloride ions take turns in both directions. Dashed boxes cut the layer into 16 pairs, "
            "each with one sodium ion and one chloride ion. Beside it: 16 pairs are 16 Na+ and 16 Cl-, so 32 ions.")
def layer(c):
    page(c, *SIZE)
    x0, y0 = 0.75, 1.1
    r = A * CHLORINE / (SODIUM + CHLORINE)
    for i, j, s in IONS:
        ch.molecule(c, (x0 + A * i, y0 + A * j), s, r=0.96 * r * (1 if s == "Cl-" else SODIUM / CHLORINE), show="symbol")
    for i in range(0, NX, 2):
        for j in range(NY):
            c.rounded_rect(x0 + A * (i - 0.5) - 0.02, y0 + A * (j - 0.5) + 0.03, x0 + A * (i + 1.5) + 0.02, y0 + A * (j + 0.5) - 0.03, 0.08, color=MARK, width=1.0, dash="dashed")
    for k, t in enumerate((r"16\ \text{pairs}", r"16\ \mathrm{Na^+}", r"16\ \mathrm{Cl^-}", r"32\ \text{ions}")):
        c.label((11.2, 4.5 - 1.05 * k), t, pos="center", color=MARK if k == 0 else "ink")
    c.segment((10.2, 1.87), (12.2, 1.87), width=0.7)
