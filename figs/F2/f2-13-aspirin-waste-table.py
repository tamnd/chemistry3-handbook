"""F2, Chapter 13, fig:was-aspirin-table. What a preparation of aspirin leaves on the bench, and where it goes."""

from _f2_13 import ACID, SOLID, SOLVENT, beaker, glove, jar, paper, tint, words

from chb.figlib import FULL, figure

LINES = [(["the liquid from the filter"], ["water, acetic acid, the acid", "that helped, some aspirin"], ["bottle for", "acids"], ACID), (["the water of the washing"], ["the same, much thinner"], ["the same", "bottle"], ACID),
         (["ethanol, if the solid", "is cleaned with it"], ["ethanol, aspirin and what", "else was in the solid"], ["bottle for", "solvents"], SOLVENT),
         (["filter paper, gloves"], ["traces"], ["bag for", "solids"], SOLID), (["the aspirin itself"], ["a product that nobody", "has tested"], ["jar with a label;", "nobody swallows it"], SOLID)]


@figure("f2-13-aspirin-waste-table", size=(FULL, 3.1), kind="graph",
        alt="A table with five lines. The liquid from the filter has water, acetic acid, the acid that helped the reaction and some aspirin in it and goes to the bottle for acids. The water of the washing goes to the "
            "same bottle. Ethanol, if the solid is cleaned with it, goes to the bottle for solvents. Filter paper and gloves go to the bag for solids. The aspirin itself is a product "
            "that nobody has tested; it goes into a jar with a label, and nobody swallows it.")
def aspirin(c):
    c.view(0, 13.4, 0, 6.9)
    for x, name in ((1.5, "what is left"), (5.9, "what is in it"), (10.1, "where it goes")):
        words(c, x, 6.55, r"\textbf{" + name + "}", pos="right")
    c.segment((0.1, 6.2), (13.3, 6.2), width=1.1)
    for i, (what, inside, place, colour) in enumerate(LINES):
        y = 5.55 - 1.22 * i
        c.polygon([(9.85, y - 0.55), (13.3, y - 0.55), (13.3, y + 0.55), (9.85, y + 0.55)], fill=tint(colour, 0.86), color=None)
        for x, lines, tone in ((1.5, what, "ink"), (5.9, inside, "ink"), (10.1, place, colour)):
            words(c, x, y + 0.19 * (len(lines) - 1), lines, pos="right", step=0.38, color=tone)
        if i < 3:
            beaker(c, 0.75, y - 0.42, 0.75, 0.8, (0.6, 0.45, 0.35)[i], (ACID, ACID, SOLVENT)[i], (0.8, 0.88, 0.85)[i])
        elif i == 3:
            paper(c, 0.5, y - 0.1, 0.38, SOLID, 0.3)
            glove(c, 1.08, y - 0.4, 0.68)
        else:
            jar(c, 0.75, y - 0.45, 0.7, 0.88, fill="#F1F1EC", level=0.45)
        if i < 4:
            c.segment((0.1, y - 0.61), (13.3, y - 0.61), width=0.4, color="muted")
