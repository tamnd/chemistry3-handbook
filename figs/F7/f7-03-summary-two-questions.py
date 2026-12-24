"""F7, Chapter 3, fig:fbd-summary. An arrow, a hand and a click, and the moves that forbid each of them."""

from _f7_02 import read
from _f7_03 import RED, WRONG, cross, dart, gem, level, page, shown

from chb.figlib import FULL, figure

COLUMNS = [("an arrow", "a dipole moment", ("a second axis", "a mirror across the axis", "the inversion", None)),
           ("a hand", "a left and a right form", ("a mirror", "the inversion", None)),
           ("a click", "a voltage from a push", ("the inversion",))]


@figure("f7-03-summary-two-questions", size=(FULL, 3.4), kind="story",
        alt="Three columns. An arrow, the dipole moment, with a water molecule: forbidden by a second axis, a mirror across the axis, the inversion, and each move Sn with n larger than 2. A hand, a left and a right form, with a molecule of penta-2,3-diene: forbidden by a mirror, the inversion, and each move Sn with n larger than 2. A click, a voltage from a push, with a pressed crystal of quartz: forbidden by the inversion.")
def summary(c):
    page(c, FULL, 3.4)
    for k, (name, words, moves) in enumerate(COLUMNS):
        x = 2.35 + 4.4 * k
        c.text((x, 8.15), name)
        c.text((x, 7.65), words, size="small", color="muted")
        c.text((x - 1.75, 3.35), "forbidden by", pos="right", gap=0, size="small", color=WRONG)
        for n, line in enumerate(moves):
            cross(c, (x - 1.6, 2.75 - 0.6 * n), 0.11)
            if line:
                c.text((x - 1.3, 2.75 - 0.6 * n), line, pos="right", gap=0, size="small")
            else:
                c.label((x - 1.3, 2.75 - 0.6 * n), r"\text{each } S_n \text{ with } n > 2", pos="right", gap=0, size="small")
        if k:
            c.segment((x - 2.15, 0.5), (x - 2.15, 8.3), color="light", width=0.8)
    v = (0, 8, 0.95, (2.35, 5.7))
    water = read("water")
    shown(c, water, v, dart(c, v, (0, -0.2, 0), (0, -1.75, 0), RED, 3.0))
    shown(c, level(read("penta-2-3-diene")), (20, 20, 0.55, (6.75, 5.4)))
    gem(c, "quartz", (26, 18, 0.95, (11.15, 5.5)))
    for side in (-1, 1):
        c.arrow((11.15 + side * 1.75, 5.5), (11.15 + side * 0.9, 5.5), color="muted", width=4)
