"""S14, Chapter 2, fig:giv-look-for-a-molecule. A crystal of salt, and three blocks with 8, 4 and 2 ions along each edge."""

from _s14_02 import STRUT, View, block, page

from chb.figlib import FULL, figure, photo


@figure("s14-02-look-for-a-molecule", size=(FULL, 1.85), kind="crystal",
        alt="Four pictures from left to right. A photograph of a crystal of salt with square corners. A drawn block with eight ions along each edge. "
            "A block with four ions along each edge. A block of eight ions, four with a plus and four with a minus, all at equal distances.")
def look_for_a_molecule(c):
    page(c, FULL, 1.85)
    photo.show(c, photo.read("photos/salt-crystal-microscope"), width=2.75, at=(0.0, 4.35), bar=False, credit=False)
    c.text((0, 0.22), "Photograph: Andrey73RUS, CC BY 4.0", pos="right", size="tiny", color="mutedtext", gap=0)
    for x, n, s in ((4.95, 8, 0.23), (8.4, 4, 0.46), (11.75, 2, 0.92)):
        block(c, View(x, 2.95, s, az=30, el=24), n, r=(0.38, 0.6))
    for x, words in ((1.37, "a grain of salt"), (4.95, "8 along each edge"), (8.4, "4 along each edge"), (11.75, "2 along each edge")):
        c.text((x, 1.02), STRUT + words)
    for x0, x1 in ((2.88, 3.42), (6.45, 6.95), (9.9, 10.4)):
        c.arrow((x0, 2.95), (x1, 2.95), color="ink", width=1.6)
