"""A2, Chapter 7, fig:shi-washed-flask. Propanone and ethyl ethanoate in one tube, invented."""

from _a2_07 import AXIS, FULL, WIDE, Signal, figure, page, proton

SIGNALS = (Signal(4.12, 10, ((7.1, 3),)), Signal(2.17, 18), Signal(2.05, 15), Signal(1.26, 15, ((7.1, 2),)))


@figure("a2-07-problem-two-in-one-tube", size=(FULL, 2.2), aspect="auto", kind="spectrum",
        alt="A proton spectrum from 5 to 0.5 ppm with areas above the signals: 10 at 4.12, 18 at 2.17, 15 at 2.05 and 15 at 1.26 ppm.")
def tube(c):
    page(c, FULL, 2.2)
    s = proton(c, (0.4, WIDE - 0.4, 1.1, 5.4), SIGNALS, 400, 5, 0.5, (5, 4, 3, 2, 1), axis=AXIS, width=3, top=0.7, cut=0.6)
    for q in SIGNALS:
        s.name(q.shift, 0.76, str(q.protons), dx={2.17: -0.12, 2.05: 0.12}.get(q.shift, 0))
