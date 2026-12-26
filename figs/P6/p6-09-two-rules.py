"""P6, Chapter 9, fig:lef-two-rules. One hydrogen atom on each line, two near each oxygen atom."""

from _p6_09 import FULL, GREY, SMALL, STORE, elements, page, water_sheet, words
from chb.figlib import figure

COLOURS = "real"


@figure("p6-09-two-rules", size=(FULL, 2.45), kind="drawing",
        alt="Left, rule 1: two lines between two oxygen atoms, 276 picometres long. On the first line the hydrogen atom is near the left "
            "end, on the second one near the right end. Right, rule 2: one oxygen atom with four lines, two hydrogen atoms near it and "
            "two far from it.")
def f(c):
    page(c, FULL, 2.45)
    words(c, 3.2, 5.8, "rule 1: one on each line", color=STORE)
    words(c, 10.0, 5.8, "rule 2: two near each oxygen atom", color=STORE)
    c.segment((6.5, 0.2), (6.5, 6.0), color=GREY, width=0.5)
    a, x0 = 3.6, 1.4
    for y, m, s in ((4.35, 0, "near the left end"), (2.45, 1, "or near the right end")):
        c.segment((x0, y), (x0 + a, y), color=GREY, width=0.9, dash="dashed")
        h = x0 + (0.35 if m == 0 else 0.65) * a
        c.segment((x0 if m == 0 else x0 + a, y), (h, y), width=2.2)
        elements.atom(c, (h, y), "H", r=0.22)
        for x in (x0, x0 + a):
            elements.atom(c, (x, y), "O", r=0.36)
        words(c, x0 + a / 2, y - 0.6, s, size=SMALL)
    c.segment((x0, 1.05), (x0 + a, 1.05), color=GREY, width=0.8, arrow="<->")
    words(c, x0 + a / 2, 0.65, "276 pm", size=SMALL, color=GREY)
    water_sheet(c, 10.0, 3.0, {(0, 0, "R"), (0, 0, "U"), (0, -1, "R"), (1, 0, "U")}, 1, 1, 2.35, big=0.36, small=0.2, reach=0.9)
    words(c, 10.35, 4.35, "near", pos="right", size=SMALL)
    words(c, 11.0, 2.55, "near", size=SMALL)
    words(c, 8.45, 2.55, "far", size=SMALL)
    words(c, 10.35, 1.35, "far", pos="right", size=SMALL)
