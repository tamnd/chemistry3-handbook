"""P3, Chapter 9, fig:ice-glacier. Two kilometres of ice on rock, and a film of water at the foot."""

from _p3_09 import ICE, WATER, WORK, page, rect, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-09-glacier-foot", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A thick body of ice on rock, with an arrow of 2000 metres from top to foot. At the foot a thin layer of water. There the pressure is 18.0 megapascals and the melting point minus 1.3 degrees.")
def glacier(c):
    page(c, FULL, 2.7)
    p = 917 * 9.81 * 2000 / 1e6
    assert round(p, 1) == 18.0 and round(p / 13.46, 1) == 1.3, p
    rect(c, 0, 0, 13.46, 6.86, "#E8F1FA", None)
    rock = [(0, 1.6), (2.2, 1.35), (4.6, 1.5), (7.2, 1.3), (9.4, 1.55), (11.2, 2.0), (13.46, 3.1)]
    top_ = [(13.46, 4.3), (12.0, 5.2), (9.8, 5.9), (6.0, 6.25), (2.6, 6.2), (0, 6.0)]
    c.path(rock + top_, closed=True, fill="#C7DDF2", color=ICE, width=0.8)
    for k in (0.25, 0.5, 0.75):
        c.path([(x, (1 - k) * 1.45 + k * 6.1 - 0.02 * k * (x - 5) ** 2 * (x > 5)) for x in [0.2 * i for i in range(0, 56)]], color="#9DBFE0", width=0.7)
    c.path(rock + [(13.46, 0), (0, 0)], closed=True, fill="#8B8378", color="#5F584E", width=0.8)
    c.path(rock[:5], color=WATER, width=4.0)
    c.arrow((3.0, 1.75), (3.0, 6.1), color=WORK, width=1.4, both=True)
    words(c, 3.25, 4.2, "2000 m of ice", WORK, pos="right")
    words(c, 6.3, 2.75, "18.0 MPa, melts at −1.3 °C", pos="right")
    c.arrow((7.6, 2.5), (6.9, 1.5), color="ink", width=1.0)
    words(c, 6.7, 0.55, "rock gives a little heat", "white")
    words(c, 7.2, 5.3, "at the top: 0.1 MPa, melts at 0 °C", ICE)
