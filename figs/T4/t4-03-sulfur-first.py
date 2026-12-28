"""T4, Chapter 3, Section 5. Hydrogen sulfide is held by zinc oxide. Without this bed it would sit on the nickel."""

from _t4_03 import FULL, NICKEL, RIGHT, WRONG, figure, page, panel, pt, says, tint, words

H = 2.55
H2S = {"H2S": [("S", 0, 0), ("H", 0.45, -0.43), ("H", -0.45, -0.43)]}


@figure("t4-03-sulfur-first", size=(FULL, H), kind="particles",
        alt="Two pictures. On the left hydrogen sulfide meets a bed of zinc oxide: the sulfur atom stays in the solid, and water flies off, so methane goes on alone. On the right there is no such bed: sulfur atoms sit on the nickel surface, and a methane molecule finds no free place.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.6, 6.6, 6.35, "with a bed of zinc oxide")
    for i in range(7):
        for j in range(2):
            sulfur = (i, j) in ((1, 0), (4, 0))
            what = ("S" if sulfur else "O") if (i + j) % 2 else "Zn"
            pt.molecule(c, (0.9 + 0.8 * i, 2.7 - 0.5 * j), what, r=0.3, show="symbol")
    pt.molecule(c, (1.6, 4.7), "H2S", r=0.24, turn=20, shapes=H2S)
    c.arrow((1.6, 4.2), (1.6, 3.3), width=1.0)
    c.arrow((4.1, 3.3), (4.1, 4.2), width=1.0)
    pt.molecule(c, (4.1, 4.75), "H2O", r=0.24, turn=20)
    pt.molecule(c, (5.6, 4.4), "CH4", r=0.24, turn=20)
    words(c, 3.35, 1.55, "ZnO + H₂S → ZnS + H₂O")
    words(c, 3.35, 1.0, "the solid keeps the sulfur{}", colour=RIGHT)
    panel(c, 6.85, 0.6, 13.35, 6.35, "without it")
    for i in range(14):
        for j in range(2):
            c.circle((7.35 + 0.4 * i + 0.2 * (j % 2), 2.45 - 0.35 * j), 0.2, color=NICKEL, width=0.7, fill=tint(NICKEL, 0.45))
    for i in range(7):
        pt.molecule(c, (7.6 + 0.8 * i, 2.88), "S", r=0.24)
    pt.molecule(c, (9.2, 4.6), "CH4", r=0.24, turn=30)
    c.arrow((9.2, 4.0), (9.2, 3.35), width=1.0)
    c.arrow((9.6, 3.35), (10.4, 4.0), width=1.0)
    pt.molecule(c, (11.8, 4.7), "H2S", r=0.24, turn=-20, shapes=H2S)
    words(c, 10.1, 1.55, "sulfur sits on the nickel")
    words(c, 10.1, 1.0, "methane finds no place", colour=WRONG)
    says(c, 13.3, 0.25, "drawn as an idea")
