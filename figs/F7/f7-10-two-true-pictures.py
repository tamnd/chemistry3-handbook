"""F7, Chapter 10, fig:cmb-two-true-pictures. Which question goes to which picture."""

from _f7_10 import DARK, METHANE, PAPER, TURN, bond_cloud, frame, page, paint, shelf, small_row, square

from chb.figlib import FULL, figure

LEFT = ("How long is a bond?", "Which angle do two bonds make?", "Which bond breaks in a reaction?")
RIGHT = ("What does one electron cost?", "How many signals does a lamp show?", "How many electrons share a level?")


@figure("f7-10-two-true-pictures", size=(FULL, 2.7), kind="drawing",
        alt="Two boxes. The left one shows methane with four bonds and has three questions: how long is a bond, which angle do two bonds make, which bond breaks in a reaction. The right one shows a level with two electrons under a level with six, and has three questions: what does one electron cost, how many signals does a lamp show, how many electrons share a level. Between them stands: the same eight electrons.")
def pictures(c):
    page(c, FULL, 2.7)
    for x, title, words in ((0.15, "four bonds", LEFT), (7.0, "two levels", RIGHT)):
        square(c, (x, 0.15), (x + 6.3, 6.0), color="light", fill=PAPER, width=1.0)
        c.text((x + 3.15, 5.65), title)
        for k, w in enumerate(words):
            c.text((x + 3.15, 1.75 - 0.55 * k), w, size="small")
    v = (28, 16, 0.82, (3.3, 3.85))
    paint([*frame(c, v, METHANE), *[q for k in range(1, 5) for q in bond_cloud(c, v, k, size=None, opacity=0.6)]])
    shelf(c, 8.9, 2.85, 0.8, small_row("A1", 2), electrons=2, color=TURN)
    shelf(c, 8.9, 4.55, 2.6, small_row("T2", 1), electrons=6, many=3, color=TURN)
    c.arrow((8.2, 2.5), (8.2, 5.1), color=DARK, width=0.9)
    c.label((8.05, 5.0), "E", pos="left", gap=0)
