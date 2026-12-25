"""I2, Chapter 9, fig:hsb-result. The ten ions in the order of the step, with names and classes."""

from _i2_09_sheet import sheet

from chb.figlib import FULL, figure


@figure("i2-09-result-two-orders", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="The ten graphs again, sorted by the step. C is iron(III), hard, minus 4.56. J copper(II), middle, minus 1.60. G manganese(II), hard, minus 1.50. E nickel(II), minus "
            "0.99. K cobalt(II), minus 0.96. A zinc(II), minus 0.90. B lead(II), minus 0.30. H cadmium(II), soft, plus 0.78. F silver(I), soft, plus 2.91. D mercury(II), soft, "
            "plus 5.73.")
def ten(c):
    order = sheet(c, FULL, 3.2, True)
    assert order == ["Fe3+", "Cu2+", "Mn2+", "Ni2+", "Co2+", "Zn2+", "Pb2+", "Cd2+", "Ag+", "Hg2+"]
