"""T4, Chapter 6, the wrong idea about coolers."""

from _t4_06 import CURVE, FOUR, FULL, METAL, STEP, WRONG, beds, cross, curve, figure, hook, mark, page, says, the_map, tower, trioxide, words

H = 3.2


@figure("t4-06-error-cooler-wastes", size=(FULL, H), kind="graph",
        alt="Two maps side by side with the same falling curve. On the left, marked with a cross, one tall bed without coolers: the line starts at 420 degrees Celsius and stops on the curve at 65 percent. On the right, marked with a hook, four beds with coolers: the staircase with the same slope ends at 98.2 percent.")
def way(c):
    page(c, FULL, H)
    for x0, steps, title, end in ((1.2, FOUR[:1], "one tall bed", 0), (8.0, FOUR, "four beds, three coolers", 1)):
        at = the_map(c, (x0, 1.2, x0 + 4.7, 6.0), (400, 700), 0, (400, 500, 600, 700), (0, 20, 40, 60, 80, 100))
        curve(c, at, trioxide, 400, 700)
        beds(c, at, steps)
        mark(c, *at(steps[-1][2], steps[-1][3]), STEP)
        words(c, x0 + 2.6, 7.45, title)
        words(c, at(560, 0)[0], at(0, 0.12)[1], rf"stops at {100 * steps[-1][3]:.0f} \%" if not end else rf"reaches {100 * steps[-1][3]:.0f} \%", halo=True, pos="right", colour=STEP)
        (hook if end else cross)(c, x0 + 0.2, 7.45)
    says(c, 13.3, 7.9, "computed")
