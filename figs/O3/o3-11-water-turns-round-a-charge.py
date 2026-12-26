"""O3, Chapter 11, fig:ipr-water-turns. Water molecules round a molecule without a charge, and round two ions."""

from _o3_11 import frame, ion, np, page, shell, spread, water, whole, words
from chb.figlib import FULL, figure


@figure("o3-11-water-turns-round-a-charge", size=(FULL, 2.2), kind="drawing",
        alt="Two frames. On the left a molecule R Cl with water molecules that point in all directions. On the right a cation with the oxygen side of each water turned to it, and a chloride with a hydrogen of each water turned to it.")
def views(c):
    page(c, FULL, 2.2)
    frame(c, 0.2, 0.55, 6.5, 4.85, "before: no charge")
    frame(c, 6.95, 0.55, 13.26, 4.85, "after: two charges")
    whole(c, 3.35, 2.7, 0.42)
    turns = np.random.default_rng(5).uniform(0, 360, 40)
    blocked = [(3.35 + d, 2.7 + e) for d in (-1.0, -0.5, 0, 0.5, 1.0) for e in (-0.2, 0.2)]
    for (x, y), t in zip(spread(17, (0.65, 1.0, 6.05, 4.4), 0.8, 4, blocked), turns, strict=False):
        water(c, x, y, t, 0.2)
    ion(c, 8.55, 2.7, "R^{+}", 1, 0.42)
    shell(c, 8.55, 2.7, 0.9, 6, 1, 30, r=0.2)
    ion(c, 11.65, 2.7, "Cl^{-}", -1, 0.42)
    shell(c, 11.65, 2.7, 0.95, 6, -1, 0, r=0.2)
    water(c, 0.75, 0.22, 0, 0.13)
    words(c, 1.1, 0.2, r"water: oxygen is $\delta-$, the two hydrogen atoms are $\delta+$", "mutedtext", "footnotesize")
