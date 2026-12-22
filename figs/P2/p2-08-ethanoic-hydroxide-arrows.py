"""P2, Chapter 8, fig:pro-ethanoic-hydroxide-arrows. The curved arrows of one proton that goes to hydroxide."""

from chb.figlib import FULL, figure, molecules


@figure("p2-08-ethanoic-hydroxide-arrows", size=(FULL, 1.3), kind="mechanism",
        alt="Left: ethanoic acid and a hydroxide ion. One curved arrow goes from a lone pair of the O atom of hydroxide "
            "to the H atom of the acid group. A second one goes from the O-H bond of the acid to its O atom. Right: "
            "the ethanoate ion, with three lone pairs on that O atom, and water.")
def ethanoic_hydroxide(c):
    molecules.steps(c, molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml"), letters=(1,))
