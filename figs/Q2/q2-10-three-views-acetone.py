"""Q2, Chapter 10, fig:irn-three-views. Acetone as a liquid, as a drawn motion and as a curve."""

from _q2_10 import EXACT, FULL, GREY, HYBRID, MARK, Strip, arrow, films, page, tint, words

from chb.figlib import figure


@figure("q2-10-three-views-acetone", size=(FULL, 2.4), kind="three-views",
        alt="Three parts. Left a flask with a clear liquid. Middle a drawn acetone molecule with one arrow on "
            "the carbon and one on the oxygen atom of the C=O bond, pointing away from each other. Right the part "
            "of a measured curve from 1900 to 1100 wavenumbers with a tall band at 1712 and three lower ones.")
def fig(c):
    page(c, FULL, 2.4)
    y = 1.35
    c.path([(1.75, y + 3.6), (1.75, y + 2.4), (0.75, y + 0.35), (0.95, y), (3.05, y), (3.25, y + 0.35), (2.25, y + 2.4), (2.25, y + 3.6)], width=1.4)
    c.path([(1.6, y + 3.6), (2.4, y + 3.6)], width=1.4)
    c.path([(1.21, y + 1.3), (0.8, y + 0.36), (0.98, y + 0.05), (3.02, y + 0.05), (3.2, y + 0.36), (2.79, y + 1.3)], closed=True, color=None, fill=tint(HYBRID, 0.85))
    c.segment((1.21, y + 1.3), (2.79, y + 1.3), color=HYBRID, width=0.9)
    # drawn: C=O 1.21 and C-C 1.52 with the scale 0.95 cm to one angstrom; the H atoms are only marks
    middle, top, left, right = (6.2, 2.75), (6.2, 3.95), (4.95, 2.02), (7.45, 2.02)
    for d in (-0.07, 0.07):
        c.segment((middle[0] + d, middle[1]), (top[0] + d, top[1]), width=1.6)
    for side, (x, z) in ((-1, left), (1, right)):
        c.segment(middle, (x, z), width=1.6)
        for dx, dz in ((0.15, -0.72), (0.8, -0.3), (0.38, 0.62)):
            c.segment((x, z), (x + side * dx, z + dz), width=1.2)
            c.circle((x + side * dx, z + dz), 0.17, color="ink", width=0.8, fill="white", layer=MARK)
    for (x, z), hue, r in ((middle, GREY, 0.26), (left, GREY, 0.26), (right, GREY, 0.26), (top, EXACT, 0.26)):
        c.circle((x, z), r, color="ink", width=0.8, fill=tint(hue, 0.6), layer=MARK)
    arrow(c, (6.2, 4.28), (6.2, 4.95), color=HYBRID, width=1.8)
    arrow(c, (6.2, 2.42), (6.2, 1.65), color=HYBRID, width=1.8)
    got = [(w, v) for w, v in films("acetone") if 1100 <= w <= 1900]
    s = Strip(c, 9.2, 13.3, y, 3.4, left=1900, right=1100, top=1.05 * max(v for _, v in got))
    s.axis(ticks=(1700, 1400, 1100), name="")
    s.draw(got, width=1.5)
    for x, name in ((2.0, "what you hold"), (6.2, "what is computed"), (11.25, "what is measured")):
        words(c, x, 0.3, name)
