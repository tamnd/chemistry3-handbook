"""F4, Chapter 6, fig:dep-two-kinds. The twelve hydrogens of the chair: six upright and six outward."""

from _f4_06 import draw_chair, page

from chb.figlib import FULL, figure


@figure("f4-06-axial-and-equatorial", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two chairs. In the first, six hydrogens stand upright, three up and three down by turns: axial. In the second, six "
            "hydrogens point outward round the ring: equatorial.")
def axial_and_equatorial(c):
    page(c, FULL, 1.9, low=0.0)
    up = {k: {"up" if k % 2 == 0 else "down": "H"} for k in range(6)}
    out = {k: {"down" if k % 2 == 0 else "up": "H"} for k in range(6)}
    for x, groups, words, color in ((3.4, up, "six upright: axial", "series2"), (10.0, out, "six outward: equatorial", "series1")):
        draw_chair(c, (x, 2.75), groups, size=1.35, colors=(color, color), reach=0.8, line=1.3)
        c.text((x, 0.4), words, color=color)
