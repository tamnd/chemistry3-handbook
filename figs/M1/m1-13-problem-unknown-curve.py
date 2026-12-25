"""M1, Chapter 13, fig:hrd-problem-unknown-curve. The invented heat-flow curve of the problem."""

from _m1_13 import COLD, FILL, HOT, area, flow, graph, page, tint, words

from chb.figlib import FULL, figure


COLD_PEAK, MELT_PEAK = (105, 25, 5, 4), (165, 35, 7, 4)
_fn, _plain = flow(step=(60, 0.4), cold=COLD_PEAK, melt=MELT_PEAK), flow(step=(60, 0.4))
assert abs(area(_fn, _plain, 80, 130) + 25) < 0.1
assert abs(area(_fn, _plain, 135, 190) - 35) < 0.1


@figure("m1-13-problem-unknown-curve", size=(FULL, 2.6), kind="graph",
        alt="A heat-flow curve from 0 to 200 degrees Celsius with a step at 60, a peak downwards at 105 with the area 25 joules per gram, and a peak upwards at 165 with the area 35 joules per gram.")
def unknown(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 200), (-0.35, 0.75), (0.9, 1.3, 13.2, 6.0), [0, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200], [], "temperature, °C", "heat flow", down=0.95)
    c.polygon([f(80 + 0.5 * k, _plain(80 + 0.5 * k)) for k in range(101)] + [f(130 - 0.5 * k, _fn(130 - 0.5 * k)) for k in range(101)], fill=tint(COLD, 0.8), color=None, layer=FILL)
    c.polygon([f(138 + 0.5 * k, _plain(138 + 0.5 * k)) for k in range(101)] + [f(188 - 0.5 * k, _fn(188 - 0.5 * k)) for k in range(101)], fill=tint(HOT, 0.8), color=None, layer=FILL)
    f.curve(_fn, 0, 200, color="ink", width=1.8, n=500)
    words(c, *f(127, -0.16), "25 J/g", COLD)
    words(c, *f(183, 0.45), "35 J/g", HOT)
