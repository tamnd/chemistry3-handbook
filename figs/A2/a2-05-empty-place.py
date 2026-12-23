"""A2, Chapter 5, fig:ifr-empty-place. A diacid and its dimethyl ester, measured. The box is round the place where the ester has nothing."""

from _a2_05 import FULL, INK, WIDTH, Curve, frame, page, record, text

from chb.figlib import figure

H = 3.3
ACID, ESTER = record("diacid-316107"), record("dimethyl-ester-313335")


@figure("a2-05-empty-place", size=(FULL, H), kind="spectrum",
        alt="Above, the curve of an acid with a wide shallow valley from 3300 to 2500 and a deep one at 1701. Below, the curve of its ester, flat between 2900 and 2500, with a deep valley at 1727. A box stands round the flat place.")
def empty(c):
    page(c, FULL, H)
    s = Curve(c, (0.3, WIDTH - 0.3, 4.75, 8.2), ACID, 3800, 1500)
    text(c, s.at(1701)[0] - 0.15, s.at(1701)[1] + 0.15, "1701", pos="left")
    text(c, s.x(2230), 5.4, "acid", size="small")
    text(c, s.x(2900), 5.75, "wide and shallow")
    c.arrow((s.x(2900), 6.0), (s.x(2700), s.at(2700)[1] - 0.12), color=INK, width=0.7)
    s = Curve(c, (0.3, WIDTH - 0.3, 1.2, 4.55), ESTER, 3800, 1500, (3500, 3000, 2500, 2000, 1500), "wavenumber in cm$^{-1}$")
    text(c, s.at(1727)[0] - 0.15, s.at(1727)[1] + 0.15, "1727", pos="left")
    text(c, s.x(2230), 1.85, "ester", size="small")
    frame(c, s.x(3300), s.x(2500), s.light(0.88), 4.5, width=1.3)
    text(c, s.x(2900), s.light(0.88), "no wide valley here", pos="below", gap=3)
