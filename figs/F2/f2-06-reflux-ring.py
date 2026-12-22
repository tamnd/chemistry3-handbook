"""F2, Chapter 6, fig:bat-reflux-ring. The height of the ring for three powers. The wall takes the same heat on each centimetre, so the height grows with the power."""

from _f2_06 import HOT, condenser, cross, dots, good, hung

from chb.figlib import FULL, figure

COLOURS = "real"
LENGTH = 13.0
SHARE = {"too little": 0.05, "right": 0.27, "too much": 1.3}      # power divided by the most that this condenser can take


@figure("f2-06-reflux-ring", size=(FULL, 3.6), panels=3, kind="drawing",
        alt="Three flasks with a condenser on each. With too little heat the wet part of the inner wall is a few drops at the lower end. With the right heat it ends in the lowest third. "
            "With too much heat the vapour fills the whole tube and comes out at the open top.")
def ring_height(a, b, d):
    for c, (cap, share) in zip((a, b, d), SHARE.items(), strict=True):
        c.view(-8.2, 8.2, -0.6, 29.0)
        c.caption = cap
        p = hung(c, (0, 0), 250, 100, neck=3.0, vapour=HOT)
        k = condenser(c, (0, float(p.port("mouth")[1])), length=LENGTH, height=share, side=1)
        y = k["ring"]
        if share < 1:
            c.segment((-1.7, y), (-3.6, y), width=1.2, color=HOT)
            c.text((-3.8, y), "ring", pos="left", gap=0, size="small", color=HOT)
        else:
            dots(c, (-2.4, k["top"][1] + 0.2, 2.4, 28.6), 26, seed=3, r=0.17, gap=0.5)
            c.text((2.9, k["top"][1] + 1.2), "vapour", pos="right", gap=0, size="small", color=HOT)
    good(b, (-6.4, 25.6), 1.0)
    cross(d, (-6.4, 25.6), 1.0)
