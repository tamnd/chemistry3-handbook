"""The sheet of the paper lab: the share of empty places on log paper, against one over the temperature."""

from _m2_vac import *


@figure("m2-09-lab-cost-against-dirt", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Empty log paper. From left to right goes 1000 divided by the temperature in kelvin, from 0.9 to 3.5. Upwards goes the share of empty places, from one in ten to the power 18 to one in a hundred. One point is drawn already, for 1000 kelvin at 1.0 times ten to the power minus 4.")
def sheet(c):
    page(c, FULL, 3.55)
    ticks = [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]
    at = plot(c, 1.6, 1.3, 11.3, 6.7, (0.9, 3.5), (-18, -2), ticks, list(range(-18, -1, 2)), "1000/$T$, with $T$ in K", "share of empty places", xwords=[f"{t:.1f}" for t in ticks], ywords=[tens(k) for k in range(-18, -1, 2)], below=0.85)
    for k in range(-17, -1, 2):
        c.segment(at(0.9, k), at(3.5, k), color="#EEF0F2", width=0.5)
    for k in range(9, 36):
        c.segment(at(k / 10, -18), at(k / 10, -2), color="#E2E5E9" if k % 5 == 0 else "#EEF0F2", width=0.6 if k % 5 == 0 else 0.5)
    p = at(1.0, math.log10(share(1000)))
    c.circle(p, 0.1, fill="ink", color="ink")
    words(c, p[0] + 0.25, p[1] + 0.3, "1000 K", "right")
    note(c, 1.6, 0.45, "computed", "right")
