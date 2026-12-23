"""Q1, Chapter 13, fig:scf-program-and-card. The parts of the program beside the lines of the page."""
from _q1_13 import FULL, GREY, KINETIC, ONE, POTENTIAL, SQUARE, STRUT, TOTAL, TWO, card, page, tint

from chb.figlib import figure

PARTS = (
    ("S = 0.4508 ...", "the card", GREY),
    ("P11 = P12 = P22 = 0", "the wrong guess", TWO),
    ("F11 = H11 + ...", "the push, three lines", KINETIC),
    ("E = (P11*(H11 + F11) ...", "the energy", TOTAL),
    ("level = (b - sqrt(...", "the square equation", ONE),
    ("k = ..., c2 = ..., c1 = ...", "the ratio", ONE),
    ("P11, P12, P22 = ...", "the new cloud", SQUARE),
    ("print(...)", "one line of your table", POTENTIAL),
)


@figure("q1-13-program-and-card", size=(FULL, 3.1), kind="drawing",
        alt="Two columns with eight rows. Left the parts of the program, right the lines of the page: the numbers of the card; all P zero, the wrong guess; the three lines with F, the push; the line with E, the energy; "
            "the level, from the square equation; k and the coefficients, the ratio; the new P, the new cloud; and print, one line of the table. An arrow at the left goes from the last row back to the row with F.")
def beside(c):
    page(c, FULL, 3.1)
    c.text((1.2, 7.45), "the program", pos="right", gap=0, color="muted")
    c.text((8.1, 7.45), "your page", pos="right", gap=0, color="muted")
    y = []
    for i, (code, words, colour) in enumerate(PARTS):
        top = 7.1 - 0.86 * i - (0.12 if i > 1 else 0)
        y.append(top - 0.36)
        card(c, 1.05, top - 0.72, 7.2, top, color=colour, fill=tint(colour, 0.9), r=0.08)
        code = code.replace("_", r"\_")
        c.text((1.2, y[-1]), rf"\texttt{{{STRUT}{code}}}", pos="right", gap=0)
        card(c, 7.95, top - 0.72, 13.3, top, color=colour, fill="white", r=0.08)
        c.text((8.1, y[-1]), STRUT + words, pos="right", gap=0, color=colour)
        c.segment((7.25, y[-1]), (7.9, y[-1]), color=colour, width=1.1)
    c.path([(1.0, y[-1]), (0.5, y[-1]), (0.5, y[2]), (1.0, y[2])], color=TOTAL, width=1.4, arrow="->")
    c.text((0.5, (y[2] + y[-1]) / 2), "again", halo=True)
