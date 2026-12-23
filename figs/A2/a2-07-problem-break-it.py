"""A2, Chapter 7, fig:shi-break-it. The sheet of the file, with areas in the units of the computer, invented."""

from _a2_07 import AXIS, FULL, WIDE, Signal, figure, page, proton

SIGNALS = ((7.1, 1, "9.1", ((8.3, 2),)), (6.6, 2, "18.2", ((8.3, 1),)), (3.8, 6, "54.9", ()), (2.1, 3, "27.3", ()))


@figure("a2-07-problem-break-it", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="A proton spectrum from 8 to 1 ppm with four signals and their areas: 9.1 at 7.1, 18.2 at 6.6, 54.9 at 3.8 and 27.3 at 2.1 ppm.")
def break_it(c):
    page(c, FULL, 2.2)
    assert all(abs(float(a) / 9.125 - n) < 0.05 for _, n, a, _ in SIGNALS)
    s = proton(c, (0.4, WIDE - 0.4, 1.1, 5.4), [Signal(p, n, j) for p, n, _, j in SIGNALS], 400, 8, 1, range(1, 9), axis=AXIS, width=5, top=0.72, cut=0.6)
    for p, _, a, _ in SIGNALS:
        s.name(p, 0.76, a)
