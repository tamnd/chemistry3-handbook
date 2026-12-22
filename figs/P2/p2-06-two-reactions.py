"""P2, Chapter 6, fig:fas-two-reactions. The slow step makes iodine, and the fast step turns it back into iodide."""

from _p2_06 import IODIDE, IODINE, VITC

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

VITAMIN = molecules.structure("structures/ascorbic-acid.yaml")
USED = molecules.structure("structures/dehydroascorbic-acid.yaml")


@figure("p2-06-two-reactions", size=(FULL, 2.75), kind="structure",
        alt="Above, the slow step: hydrogen peroxide with two hydrogen ions and two iodide ions gives an iodine molecule "
            "and two water molecules. Below, the fast step: the iodine molecule and the skeletal formula of vitamin C, "
            "with two OH groups marked, give two iodide ions, two hydrogen ions and dehydroascorbic acid, where C=O "
            "groups stand at the two marked places.")
def two_reactions(c):
    ch.conserved({"I-": 2, "H2O2": 1, "H+": 2}, {"I2": 1, "H2O": 2})
    ch.conserved({"I2": 1, "C6H8O6": 1}, {"I-": 2, "H+": 2, "C6H6O6": 1})

    def words(x, y, tex, colour="ink", pos="right"):
        c.label((x, y), tex, pos=pos, color=colour, gap=0)

    y = 5.2
    c.text((-0.2, y + 0.75), "the slow step makes iodine", pos="right", gap=0, color="muted")
    words(1.75, y, r"2\,\mathrm{I^-}", IODIDE)
    words(2.55, y, r"+\ \mathrm{H_2O_2} + 2\,\mathrm{H^+}")
    molecules.reaction_arrow(c, (5.75, y), "->", 1.5)
    words(7.5, y, r"\mathrm{I_2}", IODINE)
    words(8.25, y, r"+\ 2\,\mathrm{H_2O}")

    y = 1.6
    c.text((-0.2, 3.95), "the fast step takes it away", pos="right", gap=0, color="muted")
    words(-0.2, y, r"\mathrm{I_2}", IODINE)
    words(0.35, y, "+")
    v = molecules.skeletal(c, VITAMIN, at=(1.6, y), highlight=(9, 10), color=None)
    molecules.reaction_arrow(c, (5.65, y), "->", 0.9)
    words(6.75, y, r"2\,\mathrm{I^-}", IODIDE)
    words(7.5, y, r"+\ 2\,\mathrm{H^+}\ +")
    u = molecules.skeletal(c, USED, at=(9.95, y), highlight=(5, 7), color=None)
    low = min(v.box[1], u.box[1]) - 0.35
    for d, name, formula in ((v, "vitamin C", r"\mathrm{C_6H_8O_6}"), (u, "vitamin C, used", r"\mathrm{C_6H_6O_6}")):
        x = (d.box[0] + d.box[2]) / 2
        c.text((x, low), name, color=VITC)
        c.label((x, low - 0.5), formula, pos="center")
