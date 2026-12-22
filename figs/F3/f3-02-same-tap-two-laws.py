"""F3, Chapter 2, fig:usi-same-tap-two-laws. Two reports of "30 mg/L" and two limits, all as mg/L of nitrate."""

from _f3_02 import AS_N, COUNT, GOOD, POINT, tint

from chb.figlib import FULL, figure

U = 12.6 / 140
assert f"{30 / AS_N:.1f} {10 * AS_N:.1f} {50 / AS_N:.1f} {30 * AS_N:.0f}" == "6.8 44.3 11.3 133"


@figure("f3-02-same-tap-two-laws", size=(FULL, 1.75), kind="graph",
        alt="Two bars on an axis in milligrams of nitrate in a litre, from 0 to 140. The first report means nitrate, and its bar ends at 30, "
            "left of both limits. The second means nitrogen, and its bar ends at 133. Two dashed lines stand at 44, the limit in the "
            "United States, and at 50, the limit in England.")
def same_tap_two_laws(c):
    for y, value, words, colour, end in ((1.2, 30, "30 mg/L, the ion", GOOD, "30"), (0, 30 * AS_N, "30 mg/L, as nitrogen", COUNT, "133")):
        c.polygon([(0, y - 0.38), (value * U, y - 0.38), (value * U, y + 0.38), (0, y + 0.38)], color=colour, width=0.9, fill=tint(colour, 0.7))
        c.text((-0.2, y), words, pos="left", gap=0, color=colour)
        c.text((value * U + 0.15, y), end, pos="right", gap=0, color=colour)
    c.segment((0, -0.7), (140 * U, -0.7), width=0.8)
    for v in range(0, 141, 20):
        c.segment((v * U, -0.7), (v * U, -0.85), width=0.8)
        c.text((v * U, -1.2), str(v), pos="center", size="footnotesize")
    c.text((70 * U, -1.8), "nitrate, mg/L", pos="center")
    for v, words, side in ((10 * AS_N, "United States, 44", "left"), (50, "England, 50", "right")):
        c.segment((v * U, -0.7), (v * U, 2.0), color=POINT, width=1.0, dash="dashed")
        c.text((v * U, 2.3), words, pos=side, gap=0, color=POINT)
