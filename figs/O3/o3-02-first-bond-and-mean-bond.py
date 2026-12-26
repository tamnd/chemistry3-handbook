"""O3, Chapter 2: first bond and mean bond."""

from _o3_02 import steps
from _o3_02_draw import FULL, page, axes, bar, GREY, IN, lines, SMALL_RING, words, figure


@figure("o3-02-first-bond-and-mean-bond", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Four bars for the four steps that take methane apart: 438, 459, 426 and 341 kilojoules per mole. A dashed line "
            "across them at 416 is the mean. None of the bars ends on this line.")
def first_bond_and_mean_bond(c):
    page(c, FULL, 2.7)
    at = axes(c, (1.6, 11.3, 1.5, 6.1), (0, 4), (0, 500), [], [0, 100, 200, 300, 400, 500], "", "energy of the step, kJ/mol")
    names = [("CH_4", "CH_3"), ("CH_3", "CH_2"), ("CH_2", "CH"), ("CH", "C")]
    for k, (e, (a, b)) in enumerate(zip(steps(), names, strict=True)):
        x0, y0 = at(k + 0.2, 0)
        x1, y1 = at(k + 0.8, e)
        bar(c, x0, x1, y0, y1, SMALL_RING if k == 0 else GREY, "")
        words(c, (x0 + x1) / 2, at(0, 170)[1], f"{e:.0f}")
        words(c, (x0 + x1) / 2, 1.1, "$\\mathrm{" + a + "}$")
        words(c, (x0 + x1) / 2, 0.55, "$\\rightarrow \\mathrm{" + b + " + H}$")
    m = sum(steps()) / 4
    c.segment(at(0, m), at(4.05, m), color=IN, width=1.4, dash="dashed")
    lines(c, 11.55, at(0, m)[1], ["mean", "416"], IN, pos="right")
