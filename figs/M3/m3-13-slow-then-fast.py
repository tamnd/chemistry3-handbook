"""M3, Chapter 13. The measured length of a crack against the number of loads."""

from _m3 import BACK, CRACK, curve, dot, page, plot, rect, says, tint, words
from _m3_13 import ALU, grown, program

from chb.figlib import FULL, figure


@figure("m3-13-slow-then-fast", size=(FULL, 3.3), kind="graph",
        alt="Graph of the half length of a crack in millimetres against the number of loads. Thirteen measured points start at 2.5 "
            "millimetres, reach 5 at 142,000 loads, 10 at 200,000, 20 at 248,000 and 41 at 288,000. The curve is flat for a long "
            "time and then climbs steeply. A shaded band marks the first 142,000 loads: the first 2.5 millimetres.")
def views(c):
    page(c, FULL, 3.3)
    p = program().growth()
    at = plot(c, (1.6, 1.6, 12.6, 7.1), (0, 300), (0, 45), (0, 50, 100, 150, 200, 250, 300), (0, 10, 20, 30, 40), "number of loads, in thousands", "half length of the crack in mm", grid=True)
    rect(c, *at(0, 0), *at(142, 5.08), colour=None, width=0, fill=tint(ALU, 0.8), layer=BACK)
    curve(c, at, lambda u: grown(1000 * u), 0, 288, colour=ALU, width=1.8, n=240)
    for n, a in p:
        dot(c, *at(n / 1000, a), colour=CRACK, r=0.1)
    assert p[1] == (142000, 5.08) and p[-1] == (288000, 40.64) and p[-1][0] - p[-2][0] == 6000
    words(c, *at(71, 14), ["half of all the loads", "for 2.5 mm"], colour=ALU)
    x, y = at(285, 38)
    words(c, x - 0.75, y - 0.05, ["6,000 loads", "for the last 5 mm"], pos="left", colour=CRACK)
    says(c, 13.3, 0.25, "measured; the curve is computed")
