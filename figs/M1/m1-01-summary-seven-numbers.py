"""M1, Chapter 1, fig:btl-summary-seven-numbers. Seven codes, their units and their densities."""

from _m1_01 import group, page, tint, triangle, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

ROWS = (("1", "PET", r"$\mathrm{[O{-}CH_2{-}CH_2{-}O{-}CO{-}C_6H_4{-}CO]}_n$", "1.38", 1.38), ("2", "HDPE", r"$\mathrm{[CH_2{-}CH_2]}_n$", "0.96", 0.96),
        ("3", "PVC", r"$\mathrm{[CH_2{-}CHCl]}_n$", "1.4", 1.4), ("4", "LDPE", r"$\mathrm{[CH_2{-}CH_2]}_n$ with branches", "0.92", 0.92),
        ("5", "PP", r"$\mathrm{[CH_2{-}CH(CH_3)]}_n$", "0.90", 0.9), ("6", "PS", r"$\mathrm{[CH_2{-}CH(C_6H_5)]}_n$", "0.96 to 1.05", 1.05), ("7", "other", "not told", "not told", None))
AT = (0.9, 2.5, 6.7, 11.6)


@figure("m1-01-summary-seven-numbers", size=(FULL, 3.0), kind="map",
        alt="A table with seven rows. 1 PET 1.38. 2 HDPE 0.96. 3 PVC 1.4. 4 LDPE 0.92, with branches. 5 PP 0.90. 6 PS 0.96 to 1.05. 7 other, not told. Each row has the formula of its unit. The colour of a row says in which liquid the plastic floats.")
def table(c):
    page(c, FULL, 3.0)
    for x, t in zip(AT, ("number", "letters", "repeat unit", "density, g/cm³"), strict=True):
        words(c, x, 7.25, t, "muted")
    for k, (n, t, unit, rho, value) in enumerate(ROWS):
        y, colour = 6.45 - 0.96 * k, "ink" if value is None else group(value)
        if value is not None:
            c.polygon([(0.25, y - 0.45), (13.2, y - 0.45), (13.2, y + 0.45), (0.25, y + 0.45)], fill=tint(colour, 0.92), color=None, layer=FILL)
        triangle(c, AT[0], y - 0.09, 0.42, n, colour=colour, width=1.4)
        words(c, AT[1], y, t, colour)
        words(c, AT[2], y, unit)
        words(c, AT[3], y, rho, colour)
