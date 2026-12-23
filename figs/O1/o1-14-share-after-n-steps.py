"""O1, Chapter 14, fig:map-share-steps. What is left after one to ten steps in a row."""

from _o1_14 import INKS

from chb.figlib import FULL, figure

STEPS = (95, 80, 60)


@figure("o1-14-share-after-n-steps", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="What is left in percent, from 0 to 10 steps, as three rows of points that fall from 100. With 95 percent for each "
            "step 60 are left after ten steps. With 80 percent 51 are left after three steps and 11 after ten. With 60 percent 22 are "
            "left after three steps and less than 1 after ten.")
def share_after(c):
    c.view(-1.5, 12.6, -27, 113)
    for y in (25, 50, 75, 100):
        c.segment((0, y), (10, y), color="light", width=0.5)
    c.axes(0, 10, 0, 100, xlabel="", ylabel=r"\text{left, \%}", xticks=range(0, 11), yticks=(0, 25, 50, 75, 100), over=0.0)
    c.text((5, -20), "number of steps", color="mutedtext")
    for k, s in enumerate(STEPS):
        pts = [(n, 100 * (s / 100) ** n) for n in range(11)]
        c.path(pts, color=INKS[k], width=0.7, dash="dotted")
        for p in pts:
            c.point(p, color=INKS[k], r=1.9)
        end = pts[-1][1]
        c.text((10.25, end), f"{s} \\% a step", pos="right", color=INKS[k])
    c.text((3.15, 56), "51 \\%", pos="right", color=INKS[1])
    c.text((9.9, 18), "11 \\%", pos="center", color=INKS[1])
