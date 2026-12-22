"""F2, Chapter 13, fig:was-five. The five waste bottles by the door, each with the list of what it takes."""

from _f2_13 import ACID, BLUE, GOOD, SOLVENT, STEEL, tint, waste, words

from chb.figlib import FULL, figure

COLOURS = "real"
FIVE = [("1", ["solvents", "without", "halogen"], ["ethanol, acetone,", "hexane"], SOLVENT, 0.5), ("2", ["solvents", "with", "halogen"], ["dichloromethane"], "#7A3E8C", 0.25),
        ("3", ["acids", "in water", ""], ["acetic acid,", "washing water"], ACID, 0.6), ("4", ["bases", "in water", ""], ["sodium", "hydroxide"], GOOD, 0.35),
        ("5", ["metals", "in water", ""], ["copper sulfate"], BLUE, 0.45)]


@figure("f2-13-five-waste-bottles", size=(FULL, 2.2), kind="drawing",
        alt="Five waste bottles in five trays, with their lists. 1: solvents without halogen, such as ethanol, acetone and hexane. 2: solvents with halogen, such as dichloromethane. "
            "3: acids in water, such as acetic acid and washing water. 4: bases in water, such as sodium hydroxide. 5: metals in water, such as copper sulfate.")
def five(c):
    c.view(0, 13.4, 0.75, 5.55)
    c.segment((0.1, 2.1), (13.3, 2.1), width=1.1)
    for i, (n, kind, inside, colour, level) in enumerate(FIVE):
        x = 1.4 + 2.65 * i
        c.path([(x - 1.05, 2.6), (x - 1.0, 2.14), (x + 1.0, 2.14), (x + 1.05, 2.6)], color=STEEL, width=1.6)
        waste(c, x, 2.2, 1.65, 3.1, level, colour)
        c.rounded_rect(x - 0.72, 2.75, x + 0.72, 4.05, 0.05, fill="white", color=colour, width=1.0)
        lines = [k for k in kind if k]
        words(c, x, 3.4 + 0.19 * (len(lines) - 1), lines, step=0.38, color=colour)
        words(c, x, 1.6, inside, step=0.4)
