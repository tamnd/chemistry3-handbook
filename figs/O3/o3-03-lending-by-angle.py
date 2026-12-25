"""O3, Chapter 3: lending by angle."""

from _o3_03 import lending
from _o3_03_draw import FULL, page, axes, EMPTY_INK, GREY, np, words, figure


@figure("o3-03-lending-by-angle", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The overlap of a full bond with an empty partner against the angle from 0 to 180 degrees. It is plus 0.026 at 0 "
            "degrees, zero near 67 degrees, minus 0.050 at 120 and minus 0.081 at 180 degrees.")
def lending_by_angle(c):
    page(c, FULL, 2.7)
    at = axes(c, (1.6, 12.9, 1.15, 6.1), (0, 180), (-0.09, 0.04), [0, 30, 60, 90, 120, 150, 180], [-0.08, -0.06, -0.04, -0.02, 0, 0.02, 0.04], "angle between the two bonds, degrees", "overlap of full with empty",
              ywords=["$-$0.08", "$-$0.06", "$-$0.04", "$-$0.02", "0", "0.02", "0.04"])
    c.segment(at(0, 0), at(180, 0), color=GREY, width=0.7)
    t = np.linspace(0, 180, 181)
    c.path([at(u, v) for u, v in zip(t, lending(t))], color=EMPTY_INK, width=1.8)
    for u, text, dx, dy, pos in ((0, "hidden: 0.026", 0.25, 0.3, "right"), (67, "zero near 67°", 0.2, 0.32, "right"), (120, "120°: $-$0.050", 0.2, 0.28, "right"), (180, "anti: $-$0.081", -0.3, 0.02, "left")):
        p = at(u, float(lending(u)))
        c.circle(p, 0.085, fill="white", color=EMPTY_INK, width=1.2)
        words(c, p[0] + dx, p[1] + dy, text, pos=pos)
    words(c, at(92, 0)[0], at(0, -0.07)[1], "the size counts, not the sign", "mutedtext", pos="left")
