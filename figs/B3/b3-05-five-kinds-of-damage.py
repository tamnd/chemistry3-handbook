"""B3, Chapter 5, fig:dmg-five-kinds. The five kinds of damage of the chapter. The bond or the atom that changed is red."""

from _b3 import GREY, page, tint
from _b3_01 import panel
from _b3_05 import HOT, block, comb, frame, letter, sugar_ring, words
from _b3_strand import FILL
from chb.figlib import FULL, figure


@figure("b3-05-five-kinds-of-damage", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Five panels. 1: a sugar without a letter. 2: the ring of U, with a red oxygen where C had its nitrogen. 3: G with a red oxygen at carbon 8. 4: two rings of T joined by two red bonds. 5: a strand that is cut between a sugar and a phosphate.")
def five_kinds_of_damage(c):
    page(c, FULL, 3.5)
    s = 0.5
    boxes = ((0.1, 3.95, 3.0, 8.75, "1  a letter is lost"), (3.2, 3.95, 7.3, 8.75, "2  C became U"), (7.5, 3.95, 13.4, 8.75, "3  G has one oxygen more"),
             (0.1, 0.1, 7.3, 3.75, "4  two T are tied together"), (7.5, 0.1, 13.4, 3.75, "5  the strand is cut"))
    for x0, y0, x1, y1, name in boxes:
        panel(c, x0, y0, x1, y1, GREY, 0.96)
        words(c, x0 + 0.2, y1 - 0.4, name, "right")
    sugar_ring(c, 1.55, 5.4, (1.55, 6.4), r=0.28)
    c.segment((1.55, 5.4), (1.55, 6.1), color=HOT, width=1.6, dash="dashed")
    words(c, 1.55, 6.45, "?", colour=HOT)
    letter("U", frame((6.75, 5.95), s)).draw(c, hot={"O4", ("C4", "O4")}, fill=tint(FILL["U"], 0.8), sugar=True)
    letter("O", frame((11.75, 5.9), s)).draw(c, hot={"O8", ("C8", "O8")}, fill=tint(FILL["G"], 0.7), sugar=True)
    m = block(3.7, 1.2, 0.68)
    m.draw(c, hot={("C5", "C5b"), ("C6", "C6b")}, fill=tint(FILL["T"], 0.8), hide=("C1'", "C1'b"), side={"C7": "left", "C7b": "right"})
    comb(c, 8.75, 1.5, "GATTCA", cut=(3,), ends=True)
    c.path([(10.27, 0.95), (10.35, 1.3), (10.2, 1.45), (10.33, 1.75)], color=HOT, width=1.6)
