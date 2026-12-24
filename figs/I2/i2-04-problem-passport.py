"""I2, Chapter 4, fig:cfs-passport. A passport with three open lines."""

from _i2 import passport
from _i2_04 import formula, page
from _i2_complex import octahedron

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-04-problem-passport", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Left an iron with six water round it. Right its passport: the formula; six neighbours, octahedron; the lines for the oxidation number, the d electrons and the energy of the gap are for "
            "the reader; the gap is 10,400 per centimetre; the other lines say: not in this chapter.")
def problem_passport(c):
    page(c, FULL, 1.95)
    octahedron(c, 2.5, 2.7, "Fe", ["H2O"] * 6, s=1.35, r=0.38, m=0.34)
    blank, later = r"\_\_\_\_\_\_\_\_", "a later chapter"
    passport(c, 5.4, 4.75, {"formula": formula(r"[Fe(H_2O)_6]^{2+}"), "neighbours and shape": "6, octahedron", "oxidation number": blank, "d electrons": blank,
                            "gap": r"10,400 cm$^{-1}$ = " + r"\_\_\_\_\_\_" + " kJ/mol", "spin": later, "strongest constant": later, "one ligand stays": later},
             w=7.8, left=3.6, h=0.5, title="passport")
