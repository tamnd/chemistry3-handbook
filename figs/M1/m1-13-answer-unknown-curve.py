"""M1, Chapter 13, fig:hrd-answer-unknown-curve. The curve of the problem and the curve of the piece that was kept warm."""

from _m1_13 import COLD, ONE, TWO, area, flow, graph, page, words

from chb.figlib import FULL, figure


FIRST = flow(step=(60, 0.4), cold=(105, 25, 5, 4), melt=(165, 35, 7, 4))
WARM = flow(step=(61, 0.29), melt=(165, 35, 7, 4))
assert abs(area(WARM, flow(step=(61, 0.29)), 130, 195) - 35) < 0.1


@figure("m1-13-answer-unknown-curve", size=(FULL, 2.9), kind="graph",
        alt="Two heat-flow curves from 0 to 200 degrees Celsius. Above, the first piece: a step at 60, a peak downwards at 105 and a peak upwards at 165. Below, the piece that was kept warm: a smaller step, no peak downwards, "
            "and the same peak upwards.")
def answer(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 200), (-0.1, 1.75), (0.9, 1.3, 13.2, 6.7), [0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200], [], "temperature, °C", "heat flow", down=0.95)
    f.curve(lambda t: FIRST(t) + 1.0, 0, 200, color=ONE, width=1.8, n=500)
    f.curve(WARM, 0, 200, color=TWO, width=1.8, n=500)
    words(c, *f(22, 1.27), "the first piece", ONE)
    words(c, *f(30, 0.27), "the piece kept at 105 °C", TWO)
    words(c, *f(140, 0.92), "only in the first piece", COLD)
