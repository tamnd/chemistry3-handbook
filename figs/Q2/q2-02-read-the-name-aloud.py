"""Q2, Chapter 2, fig:lev-read-aloud. A long name taken apart."""
from _q2_02 import FORCE, FULL, GOOD, HYBRID, INK, STRUT, card, figure, lines, page, tint


@figure("q2-02-read-the-name-aloud", size=(FULL, 2.55), kind="drawing",
        alt="The name B3LYP-D4/def2-TZVP//GFN2-xTB in large letters, cut into four coloured pieces. Under each piece stands its meaning: the method B3LYP, the correction D4 for the far pull, "
            "the set def2-TZVP, and GFN2-xTB, which found the structure. A bracket over the first three says energy, one over the last says structure.")
def name(c):
    page(c, FULL, 2.55)
    parts = [("B3LYP", 0.3, 2.35, HYBRID, ("the method:", "how the electrons", "feel each other")), ("D4", 2.85, 1.35, GOOD, ("added:", "the far pull")),
             ("def2-TZVP", 4.85, 3.05, FORCE, ("the set:", "out of which functions", "the orbitals are made")), ("GFN2-xTB", 8.95, 3.4, INK, ("the level that found", "the structure"))]
    for word, x, w, colour, says in parts:
        card(c, x, 3.55, x + w, 4.45, color=colour, fill=tint(colour, 0.88), width=1.1)
        c.text((x + w / 2, 4.0), STRUT + word, size="large", color=colour)
        c.segment((x + w / 2, 3.5), (x + w / 2, 2.75 if colour != GOOD else 1.35), color=colour, width=0.8)
        lines(c, x + w / 2 if x > 0.5 else x, 2.45 if colour != GOOD else 1.05, *says, color=colour, pos="center" if x > 0.5 else "right")
    for x, w in ((2.75, "-"), (4.52, "/"), (8.42, "//")):
        c.text((x, 4.0), STRUT + w, size="large")
    for x0, x1, w in ((0.3, 7.9, "the energy"), (8.95, 12.35, "the structure")):
        c.path([(x0, 4.75), (x0, 5.0), (x1, 5.0), (x1, 4.75)], color="muted", width=1.0)
        c.text(((x0 + x1) / 2, 5.4), STRUT + w)
