"""F1, Chapter 9, fig:eig-co2-modes. The two stretching modes of carbon dioxide at three moments; the steps are in the right ratio."""

from _f1_09 import ANTI, CARBON, KEEP, OTHER, SYM, co2

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f1-09-co2-modes", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Left, the symmetric stretch at three moments: both bonds long, both normal, both short; the carbon atom stays on its line. "
            "Right, the antisymmetric stretch: the left bond long and the right one short, both normal, then the other way round; the "
            "carbon moves 2.67 times as far as each oxygen, in the opposite direction.")
def co2_modes(*cs):
    for c, moves, colour, words in zip(cs, ((-0.36, 0, 0.36), (-0.105, -0.105 * CARBON, -0.105)), (KEEP, OTHER),
                                       (f"symmetric: {SYM:,} cm⁻¹", f"antisymmetric: {ANTI:,} cm⁻¹"), strict=True):
        c.fixed = 1.0
        for x in (-1.45, 0, 1.45):
            c.path([(x, -0.5), (x, 2.75)], color="light", width=0.8, dash="dashed")
        for y, s in ((2.3, 1), (1.15, 0), (0, -1)):
            m = [s * v for v in moves]
            px = co2(c, 0, y, m, gap=1.45, scale=0.95)
            for p, v in zip(px, m, strict=True):
                if abs(v) > 1e-9:
                    c.arrow((p - v / 2, y - 0.46), (p - v / 2 - 1.5 * v, y - 0.46), color=colour, width=1.4)
        c.view(-2.35, 2.35, -0.62, 2.8)
        c.caption = words
