"""P2, Chapter 6, fig:fas-collide. A box of discs that react, at three times of one run of the simulation."""

import os

from _p2_06 import MARK, ROOT

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

SIDE, RADIUS = 8, 0.2                                  # nm, sims/P2/collide with the numbers of interactive/collide-crowd
OTHER = "#8C8C8C"
BOX = pl.read_table(os.path.join(ROOT, "sims", "P2", "collide", "out", "small-box.csv"))
LEFT = {0: 25, 40: 18, 200: 10}


@figure("p2-06-collide", size=(FULL, 2.2), panels=3, kind="particles",
        alt="Three pictures of one box with discs. At the start: 25 green discs A and 25 grey discs B. After 40 "
            "picoseconds: 18 of each are left, and 14 discs are hollow, because they have reacted. After 200 "
            "picoseconds: 10 of each are left.")
def collide(*panels):
    for c, (t, left) in zip(panels, LEFT.items(), strict=True):
        now = BOX["t_ps"] == t
        kinds = BOX["kind"][now].astype(int)
        assert (kinds == 0).sum() == (kinds == 1).sum() == left
        e = RADIUS + 0.05
        c.path([(-e, -e), (SIDE + e, -e), (SIDE + e, SIDE + e), (-e, SIDE + e)], closed=True, color="muted", width=0.6,
               layer=BACK)
        for kind, x, y in zip(kinds, BOX["x_nm"][now], BOX["y_nm"][now], strict=True):
            colour = (MARK, OTHER, "ink", "ink")[kind]
            c.circle((x, y), RADIUS, color=colour, fill=colour if kind < 2 else None, width=0.7)
        c.text((SIDE / 2, SIDE + 0.75), f"{t} ps" if t else "start")
        c.text((SIDE / 2, -0.85), f"$\\mathrm{{A}}$: {left}", color=MARK)
        c.view(-0.3, SIDE + 0.3, -2.4, SIDE + 1.3)
    c = panels[0]
    c.circle((0.4, -2.0), RADIUS, color=MARK, fill=MARK)
    c.label((0.7, -2.0), r"\mathrm{A}", pos="right", gap=1)
    c.circle((2.6, -2.0), RADIUS, color=OTHER, fill=OTHER)
    c.label((2.9, -2.0), r"\mathrm{B}", pos="right", gap=1)
    c = panels[1]
    c.circle((2.6, -2.0), RADIUS, width=0.7)
    c.text((2.9, -2.0), "product", pos="right", gap=1)
    panels[2].segment((0.8, -2.0), (5.8, -2.0), width=0.8)
    for x in (0.8, 5.8):
        panels[2].segment((x, -2.15), (x, -1.85), width=0.8)
    panels[2].text((6.0, -2.0), "5 nm", pos="right", gap=1)
