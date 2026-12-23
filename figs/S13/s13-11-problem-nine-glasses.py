"""S13, Chapter 11, fig:fam-problem-nine-glasses. Six glasses after the test. The labels of two of them were exchanged."""

from _s13 import page
from _s13_11 import NAMES, WATER, cup, free_after

from chb.figlib import FULL, figure

TRUE = [("Cl", "Cl"), ("Cl", "Br"), ("Cl", "I"), ("Br", "Cl"), ("Br", "I"), ("I", "Br")]
LABELS = [TRUE[i] for i in (0, 1, 2, 4, 3, 5)]                         # the labels of the fourth and the fifth glass are exchanged
WRONG = [k + 1 for k, (t, s) in enumerate(zip(TRUE, LABELS)) if free_after(*t) != free_after(*s)]
assert WRONG == [4, 5]


@figure("s13-11-problem-nine-glasses", size=(FULL, 1.85), kind="drawing",
        alt="Six glasses with labels. 1: chlorine and sodium chloride, almost colourless. 2: chlorine and sodium bromide, orange. 3: chlorine and sodium iodide, brown. 4: bromine and sodium iodide, orange. "
            "5: bromine and sodium chloride, brown. 6: iodine and sodium bromide, brown.")
def six(c):
    page(c, FULL, 1.85)
    for k, (true, (a, b)) in enumerate(zip(TRUE, LABELS)):
        x = 1.25 + 2.25 * k
        c.label((x, 4.35), str(k + 1), pos="center", tick=True)
        cup(c, x, 1.75, 1.5, 2.1, 0.65, WATER[free_after(*true)])
        c.text((x, 1.25), NAMES[a], pos="center", size="footnotesize")
        c.label((x, 0.75), rf"\text{{and}}\ \mathrm{{Na{b}}}", pos="center", size="footnotesize")
