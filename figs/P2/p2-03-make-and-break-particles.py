"""P2, Chapter 3, fig:hea-make-and-break. Two hydrogen molecules and one oxygen molecule over six atoms to two waters."""

from _p2_03 import HEAT_IN, HEAT_OUT
from _p2_03_atoms import H2, H2O, O2

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el

COST, PAY = 2 * H2 + O2, 2 * H2O
assert (round(COST, 2), round(PAY, 2), round(COST - PAY, 2)) == (1370.22, 1853.86, -483.64)
R = 0.5


@figure("p2-03-make-and-break-particles", size=(FULL, 2.3), kind="particles",
        alt="Three boxes from left to right. In the first are two hydrogen molecules and one oxygen molecule. In the second are "
            "the same atoms apart: four hydrogen atoms and two oxygen atoms. In the third are two water molecules. An arrow "
            "from the first to the second says: old bonds cost 1370 kilojoules. An arrow from the second to the third says: "
            "new bonds pay 1854 kilojoules.")
def make_and_break_particles(c):
    left, atoms, right = {"H2": 2, "O2": 1}, {"H": 4, "O": 2}, {"H2O": 2}
    ch.conserved(left, atoms)
    ch.conserved(atoms, right)
    for x, words in ((0, "molecules"), (4.9, "single atoms"), (9.8, "new molecules")):
        c.rounded_rect(x, 0, x + 3.6, 3.7, 0.15, width=0.9)
        c.text((x + 1.8, -0.45), words, pos="center")
    for p, name, turn in (((0.95, 2.85), "H2", 25), ((2.6, 2.2), "O2", -30), ((1.0, 0.95), "H2", -40)):
        ch.molecule(c, p, name, r=R, turn=turn)
    for p, name in (((5.6, 2.95), "H"), ((7.75, 3.05), "H"), ((5.5, 1.35), "H"), ((7.85, 0.7), "H"), ((6.65, 2.4), "O"),
                    ((6.6, 0.9), "O")):
        el.atom(c, p, name, r=R * (0.7 if name == "H" else 1), show="symbol")
    for p, turn in (((10.85, 2.6), 20), ((12.2, 1.0), 200)):
        ch.molecule(c, p, "H2O", r=R, turn=turn)
    for x, colour, words, value in ((3.75, HEAT_IN, "cost", COST), (8.65, HEAT_OUT, "pay", PAY)):
        c.arrow((x, 1.85), (x + 1.0, 1.85), color=colour, width=2.2)
        c.text((x + 0.5, 2.35), words, pos="center", color=colour)
        c.text((x + 0.5, 1.35), f"{value:.0f} kJ", pos="center", color=colour, size="footnotesize")
