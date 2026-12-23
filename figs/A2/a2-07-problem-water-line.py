"""A2, Chapter 7, fig:shi-water-line. 1,4-Dimethylbenzene in DMSO on Monday and a week later, invented."""

from _a2_07 import AXIS, FULL, STRUT, WIDE, Signal, figure, page, proton


@figure("a2-07-problem-water-line", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Two sheets from 8 to 1.5 ppm. On both stand signals at 7.05 with area 4, at 3.33, at 2.50 without a number, and at 2.25 with area 6. "
            "The one at 3.33 has the area 1 on Monday and the area 5 a week later.")
def water(c):
    page(c, FULL, 3.0)
    for y0, day, n, ticks, axis in ((4.55, "Monday", 1, (), ""), (1.1, "a week later", 5, range(2, 9), AXIS)):
        signals = [Signal(7.05, 4), Signal(3.33, n), Signal(2.50, 1), Signal(2.25, 6)]
        s = proton(c, (0.4, WIDE - 0.4, y0, y0 + 2.95), signals, 400, 8, 1.5, ticks, axis=axis, width=8, top=0.72, mark=False)
        for v, area in ((7.05, 4), (3.33, n), (2.25, 6)):
            s.name(v, 0.72 * area / 6, str(area))
        c.text((s.x(5.3), y0 + 2.2), STRUT + day)
