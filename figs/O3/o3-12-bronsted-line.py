"""O3, Chapter 12: bronsted line."""

from _o3_12 import acids, bronsted
from _o3_12_draw import FULL, page, axes, computed, lines, measured, tint, words, figure


@figure("o3-12-bronsted-line", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Logarithm of the rate constant against pKa for five acids and three compounds. Three falling straight lines, the "
            "methoxy compound highest and the nitro compound lowest. Three open points for the oxonium ion at pKa minus 1.74 "
            "lie well below the lines continued.")
def bronsted_line(c):
    page(c, FULL, 3.3)
    at = axes(c, (1.4, 9.6, 1.1, 7.7), (-2.4, 5.4), (-3.6, 5.0), [-2, 0, 2, 4], [-2, 0, 2, 4], "p$K_\\mathrm{a}$ of the acid", "$\\lg\\,(k_\\mathrm{HA}\\ \\mathrm{in\\ L/(mol\\,s)})$", ["$-$2", "0", "2", "4"])
    for i, (ink, dash, name) in enumerate((("#1D4ED8", "solid", "with CH$_3$O"), ("#1F2937", "dashed", "plain"), ("#B45309", "dash dot", "with NO$_2$"))):
        _, x, y, top = acids(i)
        alpha, a, se = bronsted(i)
        c.path([at(1.0, a - alpha), at(5.1, a - 5.1 * alpha)], color=ink, width=1.6, dash=dash)
        c.path([at(-2.0, a + 2.0 * alpha), at(1.0, a - alpha)], color=tint(ink, 0.4), width=0.8, dash="dotted")
        for u, v in zip(x, y):
            measured(c, *at(u, v), colour=ink, r=0.085)
        computed(c, *at(-1.74, top), colour=ink, r=0.1)
        words(c, 9.8, at(0, a - 5.1 * alpha)[1] + (0.1 if i == 0 else 0), name, ink, pos="right")
        words(c, 12.1, at(0, a - 5.1 * alpha)[1] + (0.1 if i == 0 else 0), f"$\\alpha$ = {alpha:.2f}", ink, pos="right")
    words(c, *at(-1.5, -0.6), "H$_3$O$^+$, not in the fit", "mutedtext", pos="right")
    lines(c, 9.9, 7.0, ["stronger acids stand", "at the left"], "mutedtext", pos="right")
    lines(c, 9.9, 5.4, ["full points: five acids", "of one family"], pos="right")
