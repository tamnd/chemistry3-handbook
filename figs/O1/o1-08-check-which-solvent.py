"""O1, Chapter 8, fig:sub-check-solvent. Three reactions, each with two solvents to choose from, for the check questions."""

from _o1_08 import page, tint, words

from chb.figlib import FULL, figure

ROWS = (("A", r"$\mathrm{(CH_3)_3C\!-\!Br}$", "the solvent itself", "ethanol with 10 \\% water", "ethanol with 50 \\% water"),
        ("B", r"$\mathrm{CH_3\!-\!Br}$", "cyanide ions", "methanol", "ethanenitrile, $\\mathrm{CH_3CN}$"),
        ("C", r"$\mathrm{CH_3\!-\!Br}$", "hydroxide ions", "ethanol with 20 \\% water", "ethanol with 40 \\% water"))


@figure("o1-08-check-which-solvent", size=(FULL, 1.75), kind="drawing",
        alt="A table with three rows. A: 2-bromo-2-methylpropane and the solvent itself, in ethanol with 10 or with 50 percent water. B: bromomethane and "
            "cyanide ions, in methanol or in ethanenitrile. C: bromomethane and hydroxide ions, in ethanol with 20 or with 40 percent water.")
def check_which_solvent(c):
    page(c, FULL, 1.75)
    for x, t in ((0.95, "the bromide"), (3.15, "the partner"), (5.85, "solvent 1"), (9.7, "solvent 2")):
        words(c, x, 4.0, t, "mutedtext", "right")
    for k, (letter, halide, partner, one, two) in enumerate(ROWS):
        y = 3.05 - 1.15 * k
        words(c, 0.4, y, letter, "accent")
        words(c, 0.95, y, halide, "ink", "right")
        words(c, 3.15, y, partner, "ink", "right")
        for x, t in ((5.7, one), (9.55, two)):
            c.polygon([(x, y - 0.38), (x + 3.7, y - 0.38), (x + 3.7, y + 0.38), (x, y + 0.38)], fill=tint("ink", 0.93), color=None)
            words(c, x + 0.12, y, t, "ink", "right")
