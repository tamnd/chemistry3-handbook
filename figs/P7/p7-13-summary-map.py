"""P7, Chapter 13, fig:pwr-summary-map. From the paper to the lamp, with a question and a number for each loss."""

from _p7_13 import MARK, STEP, STRUT, WALK, WAY, block, box, lamp, page

from chb.figlib import FULL, figure

LOSS = (("the step", STEP, ("How quick is", "the crossing?"), "$b$", ("volts for a", "factor of ten")), ("the walk", WALK, ("How long and", "how dry is it?"), "$R$", ("ohm of wall", "and wires")),
        ("the way", WAY, ("Do enough", "partners arrive?"), r"$j_{\mathrm{lim}}$", ("the ceiling", "of the current")))


@figure("p7-13-summary-map", size=(FULL, 3.0), kind="drawing",
        alt="A row from left to right: a sheet of paper with the letter E, three coloured blocks named the step, the walk and the way, and a lamp with the letter U. Under the blocks stand a question and a number: how quick is the crossing, b; how long and how dry is it, R; do enough partners arrive, the ceiling.")
def summary(c):
    page(c, FULL, 3.0)
    y = 5.6
    box(c, 0.35, y - 0.6, 1.6, y + 0.9, fill="white")
    c.text((0.97, y + 0.35), "$E$")
    c.text((0.97, y - 0.2), STRUT + "paper")
    lamp(c, 12.6, y + 0.15, 0.45)
    c.text((12.6, y - 0.75), STRUT + "$U$, lamp")
    for k, (name, colour, question, number, words) in enumerate(LOSS):
        x = 2.3 + 3.3 * k
        block(c, x, y - 0.45, x + 2.7, y + 0.75, colour, name)
        c.arrow((x - 0.55, y + 0.15), (x - 0.08, y + 0.15), width=1.3, layer=MARK)
        for n, w in enumerate(question):
            c.text((x + 1.35, 4.4 - 0.5 * n), STRUT + w)
        c.segment((x + 0.3, 3.35), (x + 2.4, 3.35), color=colour, width=1.0)
        c.text((x + 1.35, 2.75), number, color=colour)
        for n, w in enumerate(words):
            c.text((x + 1.35, 2.0 - 0.5 * n), STRUT + w)
    c.arrow((2.3 + 9.3 + 0.05, y + 0.15), (12.1, y + 0.15), width=1.3, layer=MARK)
