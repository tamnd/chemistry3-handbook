"""O3, Chapter 11, fig:ipr-pass-is-held-by-water. The height of the pass in ethanol and in water, from the same start."""

from _o3_11 import (
    OUT,
    POOR,
    SOLVENT,
    STRUT,
    height,
    hills,
    page,
    pl,
    shell,
    stretched,
    whole,
    words,
)
from chb.figlib import FULL, figure


@figure("o3-11-pass-is-held-by-water", size=(FULL, 2.8), kind="energy-profile",
        alt="Two energy curves from one start. In ethanol the pass is 113.1 kilojoules per mole above the start, in water 81.5. An arrow between the two tops says 31.6 kilojoules per mole. At the start stands the whole molecule, at the pass two ends with a sign, held by water.")
def views(c):
    page(c, FULL, 2.8)
    f = pl.Frame(c, (0, 10), (0, 130), box=(1.5, 0.9, 13.1, 6.0))
    f.axes("", "", "", "", xticks=(), yticks=(0, 50, 100), over=0.25, grid=False)
    words(c, 0.3, 6.62, "energy above the start, kJ/mol")
    c.text((7.3, 0.45), STRUT + "the bond gets longer", color="mutedtext")
    high = [height(SOLVENT[p][0]) for p in (100, 0)]
    for top, ink, dash in zip(high, (OUT, POOR), ("dashed", "solid"), strict=True):
        hills(c, f, ((0.0, 0), (1.3, 0), (6.0, top), (9.8, top - (22 if top > 100 else 40))), ink, 1.6, dash)
    whole(c, *f(1.0, 17), 0.33)
    a, b = f(6.0, high[1]), f(6.0, high[0])
    c.arrow((a[0], a[1] + 0.05), (b[0], b[1] - 0.05), color="ink", width=1.0, both=True)
    words(c, a[0] + 0.15, (a[1] + b[1]) / 2, "31.6 kJ/mol")
    c.text((f(5.0, 0)[0], b[1] + 0.25), STRUT + "ethanol, 113.1", color=OUT, pos="left", gap=0)
    words(c, *f(7.35, 83), "water, 81.5", POOR)
    x, y = f(6.0, 33)
    stretched(c, x, y, 0.95, 0.33, inside=True)
    shell(c, x - 0.95, y, 0.72, 4, 1, 105, 150, 0.14)
    shell(c, x + 0.95, y, 0.75, 4, -1, -75, 150, 0.14)
