"""P2, Chapter 7, fig:cat-iodide-arrows. The curved arrows of the first step of the cycle: iodide takes an oxygen atom."""

from chb.figlib import FULL, figure, molecules


@figure("p2-07-iodide-arrows", size=(FULL, 1.5), kind="mechanism",
        alt="Three states. First an iodide ion beside hydrogen peroxide: a curved arrow goes from a lone pair of iodine to the "
            "nearer O atom, and one from the O-O bond to the other O atom. Then I-O-H and a hydroxide ion: an arrow goes from "
            "a lone pair of hydroxide to the H atom, and one from the O-H bond to its O atom. Last the hypoiodite ion and water.")
def iodide_arrows(c):
    m = molecules.mechanism("mechanisms/hydrogen-peroxide-iodide.yaml")
    molecules.steps(c, m, letters=(1,), gap=0.25)
