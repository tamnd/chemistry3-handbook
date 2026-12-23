"""A2, Chapter 7, fig:shi-check-areas. Five signals of a substance C10H14O with areas in the units of the computer, invented."""

from _a2_07 import AXIS, FULL, WIDE, Signal, figure, page, proton

SIGNALS = ((7.2, 5, 251, ()), (3.6, 2, 101, ((6.5, 2),)), (3.0, 1, 49, ()), (2.6, 2, 99, ((7.5, 2),)), (1.6, 4, 203, ((7.0, 4),)))


@figure("a2-07-check-areas", size=(FULL, 2.3), aspect="auto", kind="spectrum",
        alt="A proton spectrum with five signals from 8 to 0 ppm. Above them stand the areas, from the left 251 at 7.2, 101 at 3.6, 49 at 3.0, "
            "99 at 2.6 and 203 at 1.6.")
def areas(c):
    page(c, FULL, 2.3)
    one = sum(a for *_, a, _ in SIGNALS) / 14
    assert all(round(a / one) == n for _, n, a, _ in SIGNALS)
    s = proton(c, (0.4, WIDE - 0.4, 1.1, 5.7), [Signal(p, n, j) for p, n, _, j in SIGNALS], 400, 8, 0, range(9), axis=AXIS, width=6, top=0.7, cut=0.45)
    for p, _, a, _ in SIGNALS:
        s.name(p, 0.76, str(a))
