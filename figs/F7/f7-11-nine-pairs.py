"""F7, Chapter 11, fig:oct-nine-pairs. Nine places for 18 electrons."""

from _f7_11 import GREEN, MIRROR, TURN, VIOLET, page, small_row, square

from chb.figlib import FULL, boxes, figure

SETS = (("A1g", 1, GREEN), ("T1u", 3, VIOLET), ("Eg", 2, MIRROR), ("T2g", 3, TURN))


@figure("f7-11-nine-pairs", size=(FULL, 1.35), kind="drawing",
        alt="Nine boxes in a line, each with one pair of electrons. Six boxes, one a1g, three t1u and two eg, are for the bonds to the six ligands. Three boxes with the name t2g are for the electrons of the metal.")
def nine(c):
    page(c, FULL, 1.35)
    x, ends = 0.7, []
    for name, many, color in SETS:
        a = x
        for _ in range(many):
            square(c, (x, 1.55), (x + 1.05, 2.6), color=color, fill="white", width=1.2)
            boxes.spin(c, x + 0.525, 2.08, "ud", height=0.6)
            x += 1.05
        c.label(((a + x) / 2, 3.05), small_row(name), pos="center", color=color)
        ends.append((a, x))
        x += 0.45 if name != "Eg" else 1.1
    for (a, _), (_, b), word in ((ends[0], ends[2], "six bonds"), (ends[3], ends[3], "metal")):
        c.path([(a, 1.35), (a, 1.2), (b, 1.2), (b, 1.35)], color="muted", width=0.9)
        c.text(((a + b) / 2, 0.75), word, size="small")
