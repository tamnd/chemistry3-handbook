"""F7, Chapter 3, fig:fbd-tests. Four tests for a hand and the things at which they fail."""

from _f7_02 import only_centre, read
from _f7_03 import level, page, sheet, shown, tag

from chb.figlib import FULL, figure

ROWS = ["an atom with four groups?", "a mirror?", "a mirror or a centre?", "any improper move?"]


@figure("f7-03-test-by-mirror-fails", size=(FULL, 3.5), kind="molecule-3d",
        alt="A table with four rows. The test for an atom with four different groups fails at penta-2,3-diene, which has a hand, and at the meso form of tartaric acid, which has none. The test for a mirror fails at the paper with four flaps and at a molecule with only a centre. The test for a mirror or a centre fails at the paper with four flaps. The test for any improper move fails at nothing and has a green hook.")
def tests(c):
    page(c, FULL, 3.5)
    c.text((0.35, 8.45), "the test", pos="right", gap=0, color="muted", size="small")
    c.text((5.4, 8.45), "it fails at", pos="right", gap=0, color="muted", size="small")
    for k, test in enumerate(ROWS):
        y = 7.1 - 1.98 * k
        c.segment((0.3, y + 1.0), (13.16, y + 1.0), color="light", width=0.8)
        c.text((0.35, y), test, pos="right", gap=0)
        if k == 0:
            shown(c, read("penta-2-3-diene", (0, 1, 0)), (20, 24, 0.42, (6.7, y + 0.2)))
            c.text((6.7, y - 0.72), "a hand, no such atom", size="small")
            shown(c, level(read("tartaric-acid-meso")), (12, 14, 0.28, (10.7, y + 0.26)))
            c.text((10.7, y - 0.72), "two such atoms, no hand", size="small")
        elif k < 3:
            sheet(c, (24, 24, 0.62, (6.7, y + 0.05)))
            if k == 1:
                shown(c, level(only_centre()), (0, 14, 0.42, (10.7, y + 0.05)))
        else:
            c.text((6.7, y), "nothing")
        tag(c, (12.95, y), k == 3, 0.18)
