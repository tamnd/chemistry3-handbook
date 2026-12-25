"""O3, Chapter 8, fig:kie-problem-map. A chain of five carbon atoms with X and H, and an empty field at each carbon atom."""

from _o3_08 import FULL, chain, figure, page
@figure("o3-08-problem-carbon-map", size=(FULL, 2.2), aspect="auto", kind="structure",
        alt="A chain of five carbon atoms, numbered 1 to 5. X stands on C2, and the hydrogen atom that leaves stands on C3. Under each carbon atom is "
            "an empty field for the forecast.")
def problem_map(c):
    page(c, FULL, 2.2)
    chain(c)
