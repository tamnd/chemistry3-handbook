"""P4, Chapter 4, fig:ste-partners. One event with one, with two and with three partners."""

from _p4_04 import BACK, FORWARD, FULL, ce, mol, other, page, pt, tint, to

from chb.figlib import figure


@figure("p4-04-one-two-three-partners", size=(FULL, 2.25), kind="particles",
        alt="Three frames. Unimolecular: a molecule of Br2 opens into two atoms. Bimolecular: a hydrogen atom meets Br2, and HBr and a "
            "bromine atom leave. Termolecular: two bromine atoms and a particle M meet, and Br2 and a fast M leave.")
def partners(c):
    page(c, FULL, 2.25)
    pt.conserved({"H": 1, "Br2": 1}, {"HBr": 1, "Br": 1})
    for i, (name, line) in enumerate((("one: unimolecular", "Br2 -> 2Br"), ("two: bimolecular", "H + Br2 -> HBr + Br"),
                                      ("three: termolecular", "2Br + M -> Br2 + M"))):
        x = 0.1 + 4.45 * i
        c.rounded_rect(x, 0.15, x + 4.3, 5.0, 0.15, color=FORWARD, width=0.9, fill=tint(FORWARD, 0.96))
        c.text((x + 2.15, 5.35), name, pos="center")
        c.label((x + 2.15, 0.65), ce(line), pos="center")
    mol(c, 1.05, 2.9, "Br2", 0.34, 20)
    to(c, 1.95, 2.55, 2.9)
    mol(c, 3.05, 3.5, "Br", 0.34)
    mol(c, 3.65, 2.2, "Br", 0.34)
    mol(c, 5.1, 3.7, "H", 0.34)
    c.arrow((5.15, 3.35), (5.3, 2.95), width=0.9, color="muted")
    mol(c, 5.5, 2.2, "Br2", 0.34, 35)
    to(c, 6.4, 6.95, 2.9)
    mol(c, 7.75, 3.7, "HBr", 0.34, 20)
    mol(c, 7.95, 2.1, "Br", 0.34)
    mol(c, 9.6, 3.9, "Br", 0.34)
    mol(c, 9.6, 1.9, "Br", 0.34)
    other(c, 10.5, 2.9, 0.34)
    c.arrow((9.65, 3.5), (9.75, 3.15), width=0.9, color="muted")
    c.arrow((9.65, 2.3), (9.75, 2.65), width=0.9, color="muted")
    to(c, 10.98, 11.5, 2.9)
    mol(c, 12.35, 2.05, "Br2", 0.34, 10)
    other(c, 12.1, 3.55, 0.34)
    c.arrow((12.48, 3.75), (13.05, 4.1), width=1.6, color=BACK)
    c.text((12.35, 4.55), "faster", pos="center", color=BACK)
