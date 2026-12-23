"""S13, Chapter 11, fig:fam-who-pushes-whom. Three halogen waters and three salts: nine glasses."""

from _s13 import page
from _s13_11 import NAMES, WATER, cup, free_after

from chb.figlib import FULL, figure

THREE = ("Cl", "Br", "I")
CHANGED = [(a, b) for a in THREE for b in THREE if free_after(a, b) != a]
assert CHANGED == [("Cl", "Br"), ("Cl", "I"), ("Br", "I")]


@figure("s13-11-who-pushes-whom", size=(FULL, 3.2), kind="drawing",
        alt="A table of glasses. The first column has the three halogen waters before: chlorine almost colourless, bromine orange, iodine brown. The next three columns show the same waters after a salt "
            "solution came to them: sodium chloride, sodium bromide, sodium iodide. Three glasses have changed, and a ring marks them: chlorine with bromide turns orange, chlorine with iodide turns brown, and "
            "bromine with iodide turns brown.")
def nine(c):
    page(c, FULL, 3.2)
    c.text((3.7, 7.6), "before", pos="center")
    c.segment((5.05, 0.3), (5.05, 7.8), color="muted", width=0.8)
    for k, words in enumerate(("sodium chloride", "sodium bromide", "sodium iodide")):
        c.text((6.55 + 2.7 * k, 7.6), words, pos="center", size="footnotesize")
    for j, a in enumerate(THREE):
        y = 5.2 - 2.35 * j
        c.text((0.2, y + 0.95), NAMES[a], pos="right", gap=0)
        c.text((0.2, y + 0.45), "in water", pos="right", gap=0, size="footnotesize", color="mutedtext")
        cup(c, 3.7, y, 1.6, 1.6, 0.7, WATER[a])
        for k, b in enumerate(THREE):
            x = 6.55 + 2.7 * k
            free = free_after(a, b)
            if free != a:
                c.rounded_rect(x - 1.12, y - 0.25, x + 1.12, y + 1.85, 0.25, color="#B91C1C", width=1.5)
            cup(c, x, y, 1.6, 1.6, 0.7, WATER[free])
            c.label((x, y + 0.55), rf"\mathrm{{{free}_2}}", pos="center", size="footnotesize", color="white" if free == "I" else "ink")
