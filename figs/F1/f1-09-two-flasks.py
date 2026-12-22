"""F1, Chapter 9, fig:eig-two-flasks. A hundred grains of each form of glucose before and after a quarter of an hour."""

from _f1_09 import FIRST, SECOND, M, hundred, matrix

from chb.figlib import FULL, figure


@figure("f1-09-two-flasks", size=(FULL, 2.5), kind="drawing",
        alt="Upper row: a hundred full blue circles, all alpha, become 80 blue and 20 open red-brown circles. Lower row: a hundred "
            "open circles, all beta, become 11 blue and 89 open ones. At the right the numbers stand as two columns of a table: "
            "0.80 and 0.20, and 0.11 and 0.89.")
def two_flasks(c):
    for y, before, after, colour, words in ((2.6, 100, round(100 * M[0, 0]), FIRST, "all α"), (0, 0, round(100 * M[0, 1]), SECOND, "all β")):
        hundred(c, (0, y), before)
        hundred(c, (4.2, y), after)
        c.arrow((2.35, y + 1), (3.85, y + 1), width=1.3)
        c.text((3.1, y + 1.35), "15 min", pos="center", gap=0)
        c.text((-0.2, y + 1), words, pos="left", gap=0, color=colour)
        c.text((6.4, y + 1.45), f"{after} α", pos="right", gap=0, color=FIRST)
        c.text((6.4, y + 0.55), f"{100 - after} β", pos="right", gap=0, color=SECOND)
    matrix(c, (10.4, 2.3), [[f"{v:.2f}" for v in r] for r in M], dx=1.35, dy=0.95, shade=(0, 1))
    c.text((9.72, 3.65), "from α", pos="center", gap=0, color=FIRST)
    c.text((11.1, 3.65), "from β", pos="center", gap=0, color=SECOND)
    c.text((12.05, 2.78), "α", pos="right", gap=0)
    c.text((12.05, 1.83), "β", pos="right", gap=0)
    c.view(-1.1, 12.5, -0.1, 4.7)
