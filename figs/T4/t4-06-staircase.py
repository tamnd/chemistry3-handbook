"""T4, Chapter 6, Section 4. Four beds and three coolers."""

from _t4_06 import COOL, CURVE, FOUR, FULL, STEP, beds, curve, figure, mark, page, says, the_map, trioxide, words

H = 3.5


@figure("t4-06-staircase", size=(FULL, H), kind="graph",
        alt="The map of conversion against temperature from 400 to 700 degrees Celsius with a staircase under the falling curve of equilibrium. Bed 1 goes from 420 degrees and 0 percent to 615 degrees and 65.1 percent. A cooler brings the gas back to 440 degrees. Bed 2 ends at 516 degrees and 90.5 percent, bed 3 at 459 degrees and 96.8 percent, and bed 4 at 434 degrees and 98.2 percent.")
def way(c):
    page(c, FULL, H)
    at = the_map(c, (1.3, 1.2, 11.6, 7.8))
    curve(c, at, trioxide, 400, 700)
    beds(c, at, FOUR)
    for _, _, e, x in FOUR:
        mark(c, *at(e, x), STEP)
    words(c, at(520, 0)[0], at(0, 0.27)[1], "bed 1", halo=True, pos="right", colour=STEP)
    words(c, at(487, 0)[0], at(0, 0.755)[1], "bed 2", halo=True, pos="right", colour=STEP)
    words(c, at(545, 0)[0], at(0, 0.6)[1], "cooler", halo=True, colour=COOL)
    for _, _, e, x in FOUR[:2]:
        words(c, at(e, 0)[0] + 0.2, at(0, x)[1] + 0.2, rf"{e:.0f} °C, {100 * x:.1f} \%", halo=True, pos="right")
    words(c, 9.4, 7.35, r"bed 3: 459 °C, 96.8 \%", halo=True, pos="right")
    words(c, 9.4, 6.9, r"bed 4: 434 °C, 98.2 \%", halo=True, pos="right")
    words(c, at(655, 0)[0], at(0, 0.35)[1], "equilibrium", halo=True, colour=CURVE)
    says(c, 13.3, 8.45, "computed")
