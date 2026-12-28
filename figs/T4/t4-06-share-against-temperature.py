"""T4, Chapter 6, Section 3. How much of the dioxide can become trioxide, at 1 and at 10 bar."""

from _t4_06 import CURVE, FULL, GREY, curve, figure, mark, page, says, the_map, trioxide, words

H = 3.1


@figure("t4-06-share-against-temperature", size=(FULL, H), kind="graph",
        alt="A graph of the conversion of sulfur dioxide at equilibrium in percent against the temperature from 400 to 700 degrees Celsius. At 1 bar the curve falls from 99 percent at 400 degrees through 97 at 450, 93 at 500, 84 at 550, 70 at 600 and 53 at 650 to 38 percent at 700 degrees. The curve for 10 bar lies above it and falls to 94 percent at 550 and 77 at 650 degrees.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 11.6, 6.75))
    curve(c, at, trioxide, 400, 700, width=2.2)
    curve(c, at, lambda t: trioxide(t, 10), 400, 700, GREY, dash="dashed")
    for t in (400, 500, 600, 700):
        p = at(t, trioxide(t))
        mark(c, *p, CURVE)
        words(c, p[0] - (0.2 if t > 400 else -0.15), p[1] - 0.33, f"{100 * trioxide(t):.0f}", halo=True, pos="left" if t > 400 else "right", colour=CURVE)
    words(c, *at(706, trioxide(700)), "1 bar", pos="right", colour=CURVE)
    words(c, *at(706, trioxide(700, 10)), "10 bar", pos="right", colour=GREY)
    says(c, 13.3, 7.4, "computed, for ideal gases")
