"""F6, Chapter 2, fig:alc-lab-spread. Ten invented coins of 5.00 g; the bars are one step of the scale."""

from _f6_02 import FULL, GREY, SLIP, SOURCE, figure, page, plane, say

MASS = (5.00, 4.98, 5.02, 4.97, 5.01, 5.00, 4.99, 5.03, 4.96, 5.01)
VOLUME = (0.56, 0.56, 0.57, 0.56, 0.56, 0.56, 0.56, 0.56, 0.56, 0.57)
BUBBLE = 0.574          # cm3: 0.56 and a bubble of 3 mm, 0.014 cm3


@figure("f6-02-lab-spread-of-coins", size=(FULL * 0.9, 2.7), aspect="auto", kind="graph",
        alt="Ten points with bars, one for each coin. All of them lie between 8.8 and 9.0 grams per cubic centimetre, and a dashed line marks the mean at 8.9. Each bar reaches about 0.16 up and down. "
            "An open point for the first trial of coin 7, with a bubble, lies at 8.7. A line for silver is far above, at 10.5.")
def spread(c):
    page(c, FULL * 0.9, 2.7)
    rho = [m / v for m, v in zip(MASS, VOLUME, strict=True)]
    mean = sum(rho) / 10
    assert all(8.75 < r < 9.05 for r in rho) and round(mean, 1) == 8.9 and round(4.99 / BUBBLE, 1) == 8.7
    at = plane(c, (1.1, 1.25, 11.9, 6.1), (0, 11), (8.4, 9.3), range(1, 11), (8.4, 8.6, 8.8, 9.0, 9.2), "coin", "density in g/cm³")
    c.segment(at(0, mean), at(11, mean), color=GREY, width=1.0, dash="dashed")
    say(c, at(10.35, 0)[0], at(0, 8.945)[1], "mean", pos="right", color=GREY)
    for k, (m, v, r) in enumerate(zip(MASS, VOLUME, rho, strict=True), 1):
        lo, hi = at(k, m / (v + 0.01)), at(k, m / (v - 0.01))
        c.segment(lo, hi, color=SOURCE, width=1.1)
        for p in (lo, hi):
            c.segment((p[0] - 0.1, p[1]), (p[0] + 0.1, p[1]), color=SOURCE, width=1.1)
        c.circle(at(k, r), 0.1, color=SOURCE, fill=SOURCE, width=0.4)
    x, y = at(7.35, 4.99 / BUBBLE)
    c.circle((x, y), 0.1, color=SLIP, fill="white", width=1.4)
    say(c, x - 0.1, at(0, 8.5)[1], "coin 7 with a bubble", color=SLIP)
    c.segment((x, y - 0.13), (x, at(0, 8.55)[1]), color=SLIP, width=0.8)
