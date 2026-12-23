"""O2, Chapter 10, fig:dir-taker. Methyl benzoate and a newcomer E: the plus beside the poor carbon atom of C=O at ortho and para, and never at meta."""

from _o2 import OUT, cross, page
from _o2_10 import POOR, arenium, group, ion, panel, same, say, tint

from chb.figlib import FULL, figure

H = 3.55
B = 0.52


@figure("o2-10-nine-drawings-for-a-taker", size=(FULL, H), aspect="auto", kind="structure",
        alt="Nine drawings of methyl benzoate with a newcomer E in three rows. In one drawing of the row ortho and in one of the row para the plus is on the ring atom that holds C=O, whose carbon atom is poor too; these two have a cross. In the row meta no drawing has a cross.")
def taker(c):
    page(c, FULL, H)
    for i, (name, place) in enumerate((("ortho", 2), ("meta", 3), ("para", 4))):
        y = 7.35 - 3.0 * i
        say(c, 0.1, y, r"\textit{" + name + "}", pos="right")
        for k in range(3):
            x = 3.0 + 3.95 * k
            bad = ion(place)[k][0] == 1
            if bad:
                panel(c, x - 1.4, y - 1.4, x + 1.75, y + 1.42, OUT, tint(OUT, 0.92), 1.2)
                cross(c, x + 1.45, y - 1.1)
            r = arenium(c, x, y - 0.3, place, k, None, B)
            top = r.out(1, 0.95)
            c.segment(r[1], top, color="ink", width=0.9)
            for s in (-0.04, 0.04):
                c.segment(top + (s * 0.5, s), top + (-0.36 + s * 0.5, 0.2 + s), color="ink", width=0.9)
            group(c, top + (-0.5, 0.29), "O", "right")
            c.segment(top, top + (0.33, 0.19), color="ink", width=0.9)
            group(c, top + (0.5, 0.29), "OCH3", "right")
            c.label(top + (0.33, -0.1), r"\delta+", pos="center", color=POOR)
            if bad:
                r.plus_in(1)
            if k:
                same(c, x - 1.95, y - 0.3)
