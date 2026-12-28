"""Q2, Chapter 10, fig:irn-three-views. Acetone as a liquid, as a motion and as a curve."""

from _q2_10 import FULL, HYBRID, Strip, acetone_up, arrows, films, page, strongest, tint, words

from chb.figlib import figure


@figure("q2-10-three-views-acetone", size=(FULL, 2.4), kind="three-views",
        alt="Three parts. Left a flask with a clear liquid. Middle a model of acetone with arrows on the carbon and the oxygen atom of the C=O bond. Right the part "
            "of a measured curve from 1900 to 1100 wavenumbers with a tall band at 1712 and three lower ones.")
def fig(c):
    page(c, FULL, 2.4)
    y, k = 1.35, 1.0
    c.path([(1.75, y + 3.6), (1.75, y + 2.4), (0.75, y + 0.35), (0.95, y), (3.05, y), (3.25, y + 0.35), (2.25, y + 2.4), (2.25, y + 3.6)], width=1.4)
    c.path([(1.6, y + 3.6), (2.4, y + 3.6)], width=1.4)
    c.path([(1.21, y + 1.3), (0.8, y + 0.36), (0.98, y + 0.05), (3.02, y + 0.05), (3.2, y + 0.36), (2.79, y + 1.3)], closed=True, color=None, fill=tint(HYBRID, 0.85))
    c.segment((1.21, y + 1.3), (2.79, y + 1.3), color=HYBRID, width=0.9)
    arrows(c, "acetone", strongest("acetone", 1700, 1900), (6.2, 3.1), 1.0 * k, 0, 0, long=1.3, rotate=acetone_up())
    got = [(w, v) for w, v in films("acetone") if 1100 <= w <= 1900]
    s = Strip(c, 9.2, 13.3, y, 3.4, left=1900, right=1100, top=1.05 * max(v for _, v in got))
    s.axis(ticks=(1700, 1400, 1100), name="")
    s.draw(got, width=1.5)
    for x, name in ((2.0, "what you hold"), (6.2, "what is computed"), (11.25, "what is measured")):
        words(c, x, 0.3, name)
