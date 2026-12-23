"""Q1, Chapter 13, fig:scf-lab-notebook-page. The empty page for one round of the lab."""
from _q1_13 import FULL, GAIN, KINETIC, ONE, SQUARE, STRUT, TOTAL, card, page

from chb.figlib import figure


@figure("q1-13-lab-notebook-page", size=(FULL, 3.55), kind="drawing",
        alt="A form with seven rows and empty fields. Row 1: the three elements of P, in grey fields, and the check that the electrons are 2.000. Row 2: F eleven, F twenty-two, F twelve. Row 3: the energy of the electrons and the energy with the nuclei. "
            "Row 4: the sum and the product of the square equation. Row 5: its lower solution, the level. Row 6: k, c two and c one, and the check of the second line with two fields that must agree. Row 7: the three new elements of P, for the next page.")
def form(c):
    page(c, FULL, 3.55)
    card(c, 0.05, 0.05, 13.41, 8.97, color="ink", r=0.1, width=0.9)
    c.label((0.4, 8.52), r"\mathrm{HeH}^+", pos="right", gap=0, size="normalsize")
    c.text((2.2, 8.52), "round", pos="right", gap=0)
    c.segment((3.35, 8.34), (4.6, 8.34), color=TOTAL, width=0.8)
    c.label((9.1, 8.52), r"S = 0.4508 \quad 1 - S^2 = 0.7968", pos="left", gap=0, color="muted")

    def field(x, y, name, w=1.85, colour="ink", grey=False, h=0.25):
        c.label((x, y), name, pos="left", gap=3, color=colour)
        c.rounded_rect(x, y - h, x + w, y + h, 0.05, color="muted", fill="muted!30" if grey else "white", width=0.8)

    step = 1.15
    tops = [8.1 - step * i for i in range(7)]
    rows = [top - 0.77 for top in tops]
    for i, (words, colour) in enumerate((("copy", SQUARE), ("the push", KINETIC), ("the energy", TOTAL), ("the equation", ONE), ("lower solution", ONE), ("the ratio", ONE), ("the new cloud", SQUARE))):
        c.segment((0.05, tops[i]), (13.41, tops[i]), color="light", width=0.9)
        c.text((0.3, tops[i] - 0.27), rf"\textbf{{{i + 1}}}\enspace {STRUT}{words}", pos="right", gap=0, color=colour, size="footnotesize", tick=True)
    c.segment((9.3, 0.05), (9.3, 8.1), color="light", width=0.9)
    c.text((9.5, 8.52), "checks", pos="right", gap=0, color=GAIN)
    xs = (1.35, 4.25, 7.15)
    for x, k in zip(xs, ("11", "12", "22"), strict=True):
        field(x, rows[0], f"P_{{{k}}}", grey=True)
        field(x, rows[6], f"P_{{{k}}}", colour=SQUARE)
    for x, k in zip(xs, ("11", "22", "12"), strict=True):
        field(x, rows[1], f"F_{{{k}}}")
    field(1.35, rows[2], "E")
    field(7.15, rows[2], r"E + 1.3669")
    field(3.45, rows[3], r"F_{11} + F_{22} - 2SF_{12}", w=1.55)
    field(7.45, rows[3], r"F_{11}F_{22} - F_{12}^2", w=1.55)
    field(1.35, rows[4], r"\varepsilon")
    for x, k in zip(xs, ("k", "c_2", "c_1"), strict=True):
        field(x, rows[5], k)
    # the checks at the right edge, in the row that they check
    c.label((9.5, tops[0] - 0.29), r"P_{11} + 2P_{12}S + P_{22}", pos="right", gap=0, color=GAIN)
    field(9.5, rows[0], "", w=1.85)
    c.label((11.5, rows[0]), "= 2.000", pos="right", gap=0, color=GAIN)
    for y, words in ((tops[5] - 0.31, r"F_{12}c_1 + F_{22}c_2"), (tops[5] - 0.84, r"\varepsilon\,(Sc_1 + c_2)")):
        c.label((9.5, y), words, pos="right", gap=0, color=GAIN)
        field(11.75, y, "", w=1.5, h=0.22)
    c.text((9.5, tops[6] - 0.35), "copy it on the", pos="right", gap=0, color="muted")
    c.text((9.5, tops[6] - 0.78), "next page", pos="right", gap=0, color="muted")
