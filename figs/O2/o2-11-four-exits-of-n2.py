"""O2, Chapter 11, fig:dzn-four-exits. What can sit where the nitrogen was: names of classes, no reagents."""

from _o2 import page
from _o2_11 import CENTRE, GREY, IN, OUT, Ring, bond, bridge, group, heading, line, panel, plus, say, tint

from chb.figlib import FULL, figure

H = 3.3


@figure("o2-11-four-exits-of-n2", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left a ring with N2 and a plus. Four arrows lead to boxes on the right: a phenol with OH, a ring with a halogen, a ring with only H at this place, and, with a dashed arrow, two rings with N=N between them. In the first three boxes the nitrogen has gone. In the last one both nitrogen atoms stay.")
def exits(c):
    page(c, FULL, H)
    r = Ring(c, 1.1, 4.2, 0.66, turn=-90)
    n, m = r.out(1), r.out(1, 2.15)
    bond(c, r[1], n, first=0, colour=OUT)
    bond(c, n, m, 3, colour=OUT)
    group(c, n, "N", colour=OUT)
    group(c, m, "N", colour=OUT)
    plus(c, n + (0.0, 0.32))
    say(c, 1.6, 2.95, "a diazonium ion")
    for k, (words, letters, note) in enumerate((("a phenol", "OH", "nitrogen has gone"), ("a halide", "X", "nitrogen has gone"), ("H again", "H", "nitrogen has gone"), ("an azo dye", "", "both N stay"))):
        y = 7.3 - 2.06 * k
        colour = CENTRE if k < 3 else IN
        c.path([(3.5, 4.2 + 0.3 * (1.5 - k)), (4.2, 4.2 + 0.3 * (1.5 - k)), (5.0, y), (5.55, y)], color=colour, width=1.4, arrow="->", dash="solid" if k < 3 else "dashed")
        panel(c, 5.65, y - 0.93, 13.35, y + 0.93, colour, tint(colour, 0.94), 1.0)
        heading(c, 11.75, y + 0.23, words, colour)
        say(c, 11.75, y - 0.27, note, GREY)
        if k < 3:
            q = Ring(c, 7.45, y, 0.5, turn=-90)
            q.guest(1, letters, colour)
        else:
            a, z, *_ = bridge(c, 6.75, y - 0.37, 0.38)
            line(c, z[2], z.out(2, 0.7))
            group(c, z.out(2, 1.0), "OH")
