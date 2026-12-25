"""M1, Chapter 13, fig:hrd-check-read-the-curve. Three invented heat-flow curves U, V and W."""

from _m1_13 import CRYSTAL, ONE, TWO, W, area, flow, graph, page, words

from chb.figlib import FULL, figure


CURVES = {"U": flow(step=(90, 0.5)), "V": flow(step=(40, 0.18), melt=(170, 60, 9, 5)), "W": flow(step=(65, 0.45), cold=(115, 32, 6, 5), melt=(210, 32, 8, 5))}
_plain = flow(step=(65, 0.45))
assert abs(area(CURVES["W"], _plain, 85, 150) + area(CURVES["W"], _plain, 170, 240)) < 0.3


@figure("m1-13-check-read-the-curve", size=(FULL * 0.95, 2.6), kind="graph",
        alt="Three curves above each other from 0 to 260 degrees Celsius. U has one step at 90 and no peak. V has a small step at 40 and one large peak upwards at 170. W has a step at 65, a peak "
            "downwards at 115 and a peak upwards of the same area at 210.")
def read(c):
    page(c, FULL * 0.95, 2.6)
    f = graph(c, (0, 260), (-0.35, 2.55), (0.9, 1.2, 12.6, 6.2), [0, 50, 100, 150, 200, 250], [], "temperature, °C", "", down=0.9)
    for k, (name, fn) in enumerate(CURVES.items()):
        up = 1.75 - 0.8 * k
        f.curve(lambda t, fn=fn, up=up: fn(t) + up, 0, 260, color=(ONE, CRYSTAL, TWO)[k], width=1.8, n=500)
        words(c, 0.55, f(0, up + 0.12)[1], name)
