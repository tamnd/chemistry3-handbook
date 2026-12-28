"""T4, Chapter 6, Section 4. The staircase with coolers that end at 480 °C. The still picture of the moving figure cnt-build-the-stairs."""

from _t4_06 import CURVE, FULL, STEP, beds, curve, figure, mark, page, says, stairs, the_map, trioxide, words

H = 3.0
HOT = stairs((420, 480, 480, 480))
assert [round(b[2]) for b in HOT] == [615, 542, 501, 486], HOT


@figure("t4-06-build-the-stairs", size=(FULL, H), kind="graph",
        alt="The map of conversion against temperature with a staircase whose coolers end at 480 degrees Celsius. Bed 1 starts at 420 degrees and ends at 615 degrees and 65.1 percent. The next beds end at 85.6 percent, at 92.7 percent and at 94.6 percent, each step shorter than the one before.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 9.0, 6.5))
    curve(c, at, trioxide, 400, 700)
    beds(c, at, HOT)
    words(c, 9.5, 6.0, "bed", pos="right", colour="mutedtext")
    words(c, 11.1, 6.0, "in", colour="mutedtext")
    words(c, 13.2, 6.0, r"end, \%", pos="left", colour="mutedtext")
    for k, (t, _, e, x) in enumerate(HOT):
        mark(c, *at(e, x), STEP)
        words(c, 9.65, 5.5 - 0.5 * k, str(k + 1), pos="right")
        words(c, 11.1, 5.5 - 0.5 * k, str(t))
        words(c, 13.0, 5.5 - 0.5 * k, f"{100 * x:.1f}", pos="left", colour=STEP)
    says(c, 13.3, 7.15, "computed")
