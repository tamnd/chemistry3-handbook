"""T4, Chapter 7: a cell that gives only soda, struck out, and the real one."""

from _t4_07 import arrow, cell, CHLORINE_INK, GREY, HYDROGEN_INK, page, says, SODA_INK, words, WRONG

from chb.figlib import FULL, figure

H = 2.7


@figure("t4-07-error-nobody-needs-it", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Above, struck out with a cross: a cell with one arrow to the word caustic soda. Below: the same cell with three arrows, to chlorine, caustic soda and hydrogen.")
def f(c):
    page(c, FULL, H)
    for y0, real in ((4.0, False), (0.9, True)):
        cell(c, 3.2, y0, 5.6, y0 + 1.9, wires=0.3)
        arrow(c, [(1.9, y0 + 0.9), (3.1, y0 + 0.9)])
        words(c, 1.1, y0 + 0.9, ["salt and", "water"])
        for dy, name, ink in ((0.75, "chlorine", CHLORINE_INK), (0.0, "caustic soda", SODA_INK), (-0.75, "hydrogen", HYDROGEN_INK)):
            if real or name == "caustic soda":
                arrow(c, [(5.75, y0 + 0.9 + 0.4 * dy), (7.9, y0 + 0.9 + dy)], colour=ink)
                words(c, 8.1, y0 + 0.9 + dy, name, pos="right", colour=ink)
    c.segment((2.9, 4.05), (5.9, 6.1), color=WRONG, width=2.2)
    c.segment((2.9, 6.1), (5.9, 4.05), color=WRONG, width=2.2)
    words(c, 11.6, 4.9, "there is no such cell", colour=GREY)
    words(c, 11.6, 1.8, ["the same moment,", "the same current"], colour=GREY)
    c.segment((0.4, 3.45), (13.0, 3.45), color=GREY, width=0.6)
    says(c, 13.3, 0.35, "drawn")
