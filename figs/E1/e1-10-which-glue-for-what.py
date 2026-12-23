"""E1, Chapter 10, fig:glu-which-glue-for-what. Four grounds, three glues, and the marks that follow from the three questions."""

from _e1_10 import box, cross, page, tick, words

from chb.figlib import FULL, figure

ROWS = ("paper", "wood", "glass, tiles", "PE and PP")
COLS = ("white wood glue", "two tubes", "instant glue")
CELL = {(0, 0): (1, "the water leaves"), (0, 1): (1, "more than it needs"), (0, 2): (0, "soaks in"),
        (1, 0): (1, "the water leaves"), (1, 1): (1, "fills a gap too"), (1, 2): (2, "only a tight fit"),
        (2, 0): (0, "the water stays in"), (2, 1): (1, "nothing must leave"), (2, 2): (2, "only a tight fit"),
        (3, 0): (0, "does not wet it"), (3, 1): (0, "does not wet it"), (3, 2): (0, "does not wet it")}


@figure("e1-10-which-glue-for-what", size=(FULL, 2.7), kind="drawing",
        alt="A table. White wood glue: a tick for paper and for wood, since the water leaves; a cross for glass and tiles, since the water stays in. Two tubes: a tick for paper, wood, and glass and tiles. "
            "Instant glue: a cross for paper, since it soaks in; a tick in brackets for wood and for glass and tiles, only a tight fit. PE and PP: a cross for all three, since the glue does not wet them.")
def table(c):
    page(c, FULL, 2.7)
    x, w, y, h = 2.5, 3.65, 5.5, 1.17
    for j, t in enumerate(COLS):
        words(c, x + w * (j + 0.5), 6.15, t)
    for i, t in enumerate(ROWS):
        words(c, 0.1, y - h * (i + 0.5), t, pos="right", gap=0)
        for j in range(3):
            mark, why = CELL[i, j]
            x0, y1 = x + w * j, y - h * i
            box(c, x0 + 0.04, y1 - h + 0.04, x0 + w - 0.04, y1 - 0.04, fill=("#FEF2F2", "#ECFDF5", "#F7FEE7")[mark])
            m = (x0 + w / 2, y1 - 0.36)
            if mark:
                tick(c, *m, 0.17)
            else:
                cross(c, *m, 0.15)
            if mark == 2:
                for s, a in ((-1, "("), (1, ")")):
                    words(c, m[0] + 0.33 * s, m[1], a)
            words(c, x0 + w / 2, y1 - 0.8, why, size="footnotesize")
