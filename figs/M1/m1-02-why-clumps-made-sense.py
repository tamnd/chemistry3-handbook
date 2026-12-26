"""M1, Chapter 2, fig:gnt-why-clumps. Four facts of the time and the answer of each picture."""

from _m1_02 import CHAIN, FULL, SMALL, bold, figure, page, table

ROWS = [["", bold("the clump says"), bold("the chain says")],
        [["A solution holds", "large particles."], ["Many small molecules", "hold together, as in soap."], ["Each particle is", "one molecule."]],
        [["Rubber makes no", "crystals and does not", "melt at one temperature."], ["It is not clean yet."], ["Its chains do not", "have one length."]],
        [["The box of the", "X-rays is small."], ["So the molecule", "is small."], ["The box shows one", "piece of the chain."]],
        [["The freezing point", "hardly falls."], ["The method fails", "for such substances."], ["There are few", "molecules in a gram."]]]


@figure("m1-02-why-clumps-made-sense", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="A table with four facts and the answer of the clump and of the chain to each: large particles in a solution, no crystals, a small box in the X-rays, and a freezing point that hardly falls. Each picture has an answer in each row.")
def sense(c):
    page(c, FULL, 2.55)
    table(c, 0.1, 6.4, [4.45, 4.5, 4.3], ROWS, [0.6, 1.2, 1.65, 1.2, 1.2], inks=["ink", SMALL, CHAIN])
