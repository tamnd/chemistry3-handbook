"""Q2, Chapter 1, fig:pln-depth. Three bars; the second and the third are enlarged pieces of the one before."""
from _q2_01 import FORCE, FULL, GOOD, HF, KJ, LADDER, WATER, bar, figure, lines, page


@figure("q2-01-depth-of-the-well-to-scale", size=(FULL, 2.5), kind="drawing",
        alt="Three horizontal bars of the same length under each other. The first, 199,608 kilojoules per mole, is the whole energy of a water molecule; a thin green slice of 0.3 percent at its end is what the bonds give. "
            "Lines open this slice to the second bar, 652 kilojoules. A slice of 0.6 percent of it opens to the third bar, 4 kilojoules, a gap between two shapes.")
def depth(c):
    page(c, FULL, 2.5)
    whole, bonds, gap = -WATER["cc-pvdz"] * KJ, (76.06705 - 75.81877) * KJ, 4.0
    assert round(whole) == 199608 and 651 < bonds < 653 and LADDER["cc-pv5z"]["functions"] == "201"
    x0, x1, h = 0.35, 9.0, 0.62
    ys = (5.05, 2.95, 0.85)
    names = (("the whole molecule", "199 608 kJ/mol"), ("three atoms join", "652 kJ/mol"), ("a gap between shapes", "4 kJ/mol"))
    for y, colour, words in zip(ys, (HF, GOOD, FORCE), names, strict=True):
        bar(c, x0, y, x1, y + h, colour, k=0.6)
        lines(c, 9.25, y + 0.52, *words, pos="right", color=colour)
    for y, low, part, colour in ((ys[0], ys[1], bonds / whole, GOOD), (ys[1], ys[2], gap / bonds, FORCE)):
        a = x1 - part * (x1 - x0)
        bar(c, a, y, x1, y + h, colour, k=0.0, width=0.6)
        c.segment((a, y), (x0, low + h), color=colour, width=0.8, dash="dashed")
        c.segment((x1, y), (x1, low + h), color=colour, width=0.8, dash="dashed")
    lines(c, 8.75, 3.95, r"0.3\,\% of the bar, enlarged 300 times", pos="left", color="muted")
    lines(c, 8.75, 1.85, r"0.6\,\% of the bar, enlarged 160 times", pos="left", color="muted")
    assert 295 < whole / bonds < 315 and 155 < bonds / gap < 168
