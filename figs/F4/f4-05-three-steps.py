"""F4, Chapter 5, fig:ske-three-steps. Hexane from all its letters to a zigzag, in three steps."""

import dataclasses

from _f4_skel import MARK, centred, page, skeleton

from chb.figlib import FULL, figure, molecules

HEXANE = molecules.structure("structures/hexane.yaml")
STRAIGHT = dataclasses.replace(HEXANE, xy=[(float(k), 0.0) for k in range(6)])
assert HEXANE.counts == {"C": 6, "H": 14}
X, B = 3.75, 0.88


@figure("f4-05-three-steps", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Hexane, C6H14, drawn four times. First with 6 letters C and 14 letters H. Step 1 leaves out the hydrogens, and a "
            "straight chain of six letters C stays. Step 2 leaves out the letters C, and one straight line stays, in which "
            "nobody can count. Step 3 bends the line at each carbon: a zigzag with two ends and four corners.")
def three_steps(c):
    page(c, FULL - 0.06, 2.72)
    full = STRAIGHT.with_hydrogens()
    places = [(float(k), 0.0) for k in range(6)]
    for k in range(6):                                  # the hydrogens above and below, and one at each end
        places += [(k, 1.0), (k, -1.0)] + ([(-1.0, 0.0)] if k == 0 else [(6.0, 0.0)] if k == 5 else [])
    full = dataclasses.replace(full, xy=places)
    centred(c, (X, 5.6), lambda cc, at: molecules.skeletal(cc, full, at, B, letters="all"))
    for k in range(6):
        c.label((X + (k - 2.5) * B, 3.65), r"\mathrm{C}", pos="center")
        if k < 5:
            c.segment((X + (k - 2.5) * B + 0.2, 3.65), (X + (k - 1.5) * B - 0.2, 3.65), width=molecules.LINE)
    c.segment((X - 2.5 * B, 2.3), (X + 2.5 * B, 2.3), width=molecules.LINE)
    skeleton(c, HEXANE, (X, 0.85), bond=B)
    for y0, y1, n, words, note in ((4.45, 3.95, 1, "leave out the hydrogens on carbon", "6 letters"),
                                   (3.25, 2.7, 2, "leave out the letters C", "0 letters, and no way to count"),
                                   (1.95, 1.4, 3, "bend the line at each carbon", "2 ends and 4 corners")):
        c.path([(X, y0), (X, y1)], arrow="->", color=MARK, width=1.4)
        c.circle((7.6, (y0 + y1) / 2), 0.2, fill=MARK, color=MARK)
        c.text((7.6, (y0 + y1) / 2), str(n), color="white")
        c.text((7.95, (y0 + y1) / 2), r"\strut " + words, pos="right", color=MARK)
        c.text((7.95, (y0 + y1) / 2 - 0.45), r"\strut " + note, pos="right", color="mutedtext")
    c.text((7.95, 5.6), r"\strut 20 letters", pos="right", color="mutedtext")
