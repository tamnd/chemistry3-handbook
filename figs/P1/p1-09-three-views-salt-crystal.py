"""P1, Chapter 9, fig:bon-three-views-salt-crystal. Grains of table salt in three views."""

from _p1_09 import anion, block, cation

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("p1-09-three-views-salt-crystal", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of table salt. What you see: grains under a magnifying glass, most of them small cubes. What "
            "the particles do: sodium ions and chloride ions side by side in rows, each sodium ion between chloride "
            "ions and each chloride ion between sodium ions, with no gap that would part one pair from the rest. What "
            "the symbols say: NaCl means one sodium ion for each chloride ion.")
def three_views_salt_crystal(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    see.circle((5, 4.7), 4.2, fill="#37414A", color="ink", width=2.0)
    for x, y, w, h in ((4.6, 6.4, 1.2, 1.1), (2.4, 5.2, 1.3, 1.3), (6.4, 4.7, 1.25, 1.25), (4.3, 3.5, 1.35, 1.2),
                       (2.2, 2.7, 1.0, 1.2), (6.3, 2.3, 1.1, 1.0), (4.4, 1.3, 1.0, 0.9)):
        block(see, x, y, w, h)
    for i in range(5):
        for j in range(5):
            (cation if (i + j) % 2 else anion)(do, 1.24 + 1.88 * i, 1.0 + 1.85 * j, r=0.74 if (i + j) % 2 else 0.98,
                                               size="scriptsize")
    symbols.label((5, 7.4), r"\mathrm{NaCl(s)}", pos="center")
    symbols.text((5, 5.0), "one", pos="center")
    symbols.label((5, 4.1), r"\mathrm{Na^+}\ \text{for each}\ \mathrm{Cl^-}", pos="center")
    symbols.text((5, 1.9), "a ratio, not a molecule", pos="center", color="muted")
