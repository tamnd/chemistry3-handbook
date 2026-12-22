"""F1, Chapter 2, fig:lgs-concentration-scale. All concentrations in water on one ruler of powers of ten."""

from _f1_02 import CUBE, GREEN, ONE_DROP, ONE_LITRE, RED, SALT, WATER, ruler

from chb.figlib import FULL, figure

ABOVE = ((ONE_LITRE, ("one molecule", "in a litre"), "right"), (1e-14, (r"$\mathrm{H^+}$ in lye,", "1 mol/L"), "center"),
         (1e-7, (r"$\mathrm{H^+}$ in", "clean water"), "center"), (WATER, ("water", "itself"), "center"))
BELOW = ((ONE_DROP, ("one molecule", "in a drop"), "center"), (CUBE, ("a sugar cube", "in a pool"), "center"),
         (SALT, ("9 g of salt", "in a litre"), "center"))


@figure("f1-02-concentration-scale", size=(FULL, 1.75), kind="graph",
        alt="A ruler from ten to the minus 24 to ten to the 2 mol per litre. From left to right: one molecule in a litre, one molecule "
            "in a drop, hydrogen ions in lye at ten to the minus 14, a sugar cube in a pool at 3.5 times ten to the minus 9, "
            "hydrogen ions in clean water at ten to the minus 7, salt with 9 grams in a litre at 0.15, and water itself at 55.")
def concentration_scale(c):
    at = ruler(c, 0, 0, 0.78, -24, 2, color=GREEN, minor=False, every=4)
    for rows, way in ((ABOVE, 1), (BELOW, -1)):
        for value, words, pos in rows:
            x = at(value)
            c.segment((x, 0 if way > 0 else -0.95), (x, 1.0 if way > 0 else -1.65), color=RED, width=0.9)
            c.points([(x, 0)], color=RED, r=2.4)
            first = 2.1 if way > 0 else -2.05
            for i, w in enumerate(words):
                c.text((x if pos == "center" else x - 0.4, first - 0.72 * i), w, pos=pos, gap=0)
    c.text((20.28, 0), "mol/L", pos="right", gap=6)
