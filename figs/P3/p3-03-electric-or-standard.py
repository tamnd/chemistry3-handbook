"""P3, Chapter 3, fig:tab-calibrate. Two ways to the heat capacity: a heater, or a sample with a known heat."""

from _p3_03 import HEAT, MATTER, WORK, bucket, grey, page, rect, tint, words

from chb.figlib import FULL, figure

W0, RISE = 49.357 * 4.9289 * 300.01, 5.1022
SAMPLE, RISE2 = 1.4711, 2.7296


@figure("p3-03-electric-or-standard", size=(FULL, 2.6), aspect="auto", kind="apparatus",
        alt="Two calorimeters. The left one has a heater: 72,985 joules of electric work and a rise of 5.102 kelvin give 14,305 joules per kelvin. In the "
            "right one 1.4711 g of benzoic acid with a known heat burns with its fuse: 38,931 joules and a rise of 2.730 kelvin give 14,262.")
def two(c):
    page(c, FULL, 2.6)
    assert round(W0) == 72985 and round(W0 / RISE) in (14305, 14304)
    known = SAMPLE * 26433 + 45                                 # the sample, and the fuse
    assert round(known) == 38931
    for x, title, col in ((2.1, "a heater", WORK), (8.9, "a known sample", HEAT)):
        words(c, x + 0.2, 6.2, title, col)
    for x in (2.1, 8.9):
        bucket(c, x, 1.35, 1.0, burning=x > 5)
    # the heater: a coil in the water beside the vessel
    pts = [(0.98 + 0.12 * (k % 2), 1.7 + 0.17 * k) for k in range(12)]
    c.path(pts, color=WORK, width=2.0)
    c.path([(0.98, 1.7), (0.9, 5.15), (0.2, 5.15)], color=WORK, width=1.0)
    c.path([pts[-1], (1.1, 4.75), (0.2, 4.75)], color=WORK, width=1.0)
    c.text((0.15, 5.45), r"\strut current", color=WORK, pos="right", gap=0)
    for x, col, lines in ((4.15, WORK, ("in: $72{,}985$ J", "rise: $5.102$ K", r"$C = 14{,}305$ J/K")),
                          (10.95, HEAT, (f"in: ${known:,.0f}$ J".replace(",", "{,}"), "rise: $2.730$ K", rf"$C = {known / RISE2:,.0f}$ J/K".replace(",", "{,}")))):
        rect(c, x, 2.1, x + 2.5, 4.5, tint(col, 0.92), col, 0.9)
        for k, t in enumerate(lines):
            c.text((x + 1.25, 4.0 - 0.7 * k), t if t.startswith("$") else r"\strut " + t, gap=0, size="footnotesize")
    grey(c, 3.3, 0.85, "voltage, current and time")
    grey(c, 10.3, 0.85, "mass, and a heat from a paper")
    c.text((6.73, 0.25), r"\strut two ways to one number: the heat capacity of the calorimeter", color=MATTER, gap=0)
