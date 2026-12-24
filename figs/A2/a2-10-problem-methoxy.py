"""A2, Chapter 10, fig:crs-methoxy. The three methoxymethylbenzenes, for a problem."""

from _a2_10 import FULL, figure, page, suspect


@figure("a2-10-problem-methoxy", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Three cards. In 1-methoxy-2-methylbenzene the OCH3 and the CH3 are at neighbouring corners of the ring, in 1-methoxy-3-methylbenzene one corner is "
            "between them, and in 1-methoxy-4-methylbenzene they are at opposite corners.")
def methoxy(c):
    page(c, FULL, 1.85)
    for k in range(3):
        name = f"1-methoxy-{k + 2}-methylbenzene"
        suspect(c, f"structures/{name}.yaml", 2.25 + 4.48 * k, 2.35, 4.3, 4.5, name, bond=0.88)
