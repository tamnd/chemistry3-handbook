"""T4, Chapter 6, Section 4. One bed on the map."""

from _t4_06 import CURVE, FOUR, FULL, GREY, STEP, beds, curve, figure, mark, page, says, the_map, trioxide, words

H = 3.0


@figure("t4-06-one-bed", size=(FULL, H), kind="graph",
        alt="The map of conversion against temperature from 400 to 700 degrees Celsius. The curve of equilibrium falls from 99 to 38 percent. A straight line starts at 420 degrees and 0 percent, leans to the right and meets the curve at 615 degrees and 65 percent. A dotted line straight up from the start shows that the curve is at 98.7 percent at 420 degrees.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 11.6, 6.5))
    curve(c, at, trioxide, 400, 700)
    c.segment(at(420, 0), at(420, trioxide(420)), color=GREY, dash="dotted", width=1.3)
    beds(c, at, FOUR[:1])
    t, _, e, x = FOUR[0]
    mark(c, *at(t, 0), STEP)
    mark(c, *at(e, x), STEP)
    words(c, at(424, 0)[0], at(0, 0.62)[1], ["If it stayed at 420 °C,", r"it would get to 98.7 \%."], halo=True, pos="right", colour=GREY)
    words(c, at(533, 0)[0], at(0, 0.24)[1], ["the gas in the bed:", r"30 K for each 10 \%"], halo=True, pos="right", colour=STEP)
    words(c, at(e + 6, 0)[0], at(0, x + 0.045)[1], rf"{e:.0f} °C, {100 * x:.0f} \%: the end", halo=True, pos="right", colour=STEP)
    words(c, at(655, 0)[0], at(0, 0.35)[1], "equilibrium", halo=True, colour=CURVE)
    says(c, 13.3, 7.15, "computed")
