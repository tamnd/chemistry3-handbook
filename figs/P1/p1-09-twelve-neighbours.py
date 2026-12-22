"""P1, Chapter 9, fig:bon-twelve-neighbours. The 12 neighbours of one copper atom: six in its layer, three above, three below."""

import math

from _p1_09 import MARK, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
SIX = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in range(0, 360, 60)]
HOLLOW = 1 / 3 ** 0.5
ABOVE = [(HOLLOW * math.cos(math.radians(a)), HOLLOW * math.sin(math.radians(a))) for a in (30, 150, 270)]
BELOW = [(-x, -y) for x, y in ABOVE]
assert len(SIX) + len(ABOVE) + len(BELOW) == 12
HIGH = (2 / 3) ** 0.5                                      # from one layer to the next, in units of the distance
assert all(abs(math.hypot(*p, HIGH) - 1) < 1e-12 for p in ABOVE + BELOW)


@figure("p1-09-twelve-neighbours", size=(FULL, 2.0), panels=3, kind="particles",
        alt="A layer of copper atoms seen from above, three times. First the atom in the middle with six atoms around it "
            "that touch it. Then the same layer with three more atoms on top, in the hollows around the middle atom. "
            "Last the same layer, pale, and three atoms under it in the other three hollows.")
def twelve_neighbours(*panels):
    for i, (c, words) in enumerate(zip(panels, ("six in its own layer", "three above", "three below"), strict=True)):
        c.view(-1.65, 1.65, -1.55, 1.55)
        c.caption = words
        if i == 2:
            for p in BELOW:
                el.atom(c, p, "Cu", r=0.5, show="none")
        for p in SIX:
            if i:
                c.circle(p, 0.5, color="muted", width=0.7, fill="white" if i == 1 else "none")
            else:
                el.atom(c, p, "Cu", r=0.5)
        if i == 0:
            c.circle((0, 0), 0.5, fill=MARK, width=0.7)
            c.text((0, 0), "this one", color="white", size="scriptsize")
        else:
            c.circle((0, 0), 0.5, color=MARK, width=1.6, fill=tint(MARK, 0.75) if i == 1 else "none")
        if i == 1:
            for p in ABOVE:
                el.atom(c, p, "Cu", r=0.5)
