"""M1, Chapter 13, fig:hrd-ice-against-a-plastic. The peak of ice and the peak of PET on scales of equal width."""

from _m1_13 import HOT, flow, graph, minus, page, words

from chb.figlib import FULL, figure


ICE = flow(melt=(0, 30, 0.5, 0.35), drift=0)
PET = flow(melt=(248.2, 160, 8.5, 4.5), drift=0)


@figure("m1-13-ice-against-a-plastic", size=(FULL, 2.3), kind="graph",
        alt="Two graphs of heat flow over 60 degrees each. Left: ice has a peak like a needle at 0 degrees Celsius. Right: the crystals of PET have a broad peak from about 225 to 260 degrees.")
def ice(c):
    page(c, FULL, 2.3)
    for x0, a, fn, name in ((0.5, -30, ICE, "ice"), (7.5, 210, PET, "crystals of a drink bottle")):
        f = graph(c, (a, a + 60), (0, 6.2), (x0, 1.3, x0 + 5.7, 4.9), [a + 15 * k for k in range(5)], [], "temperature, °C", "", xl=[minus(a + 15 * k) for k in range(5)], down=0.9, grid=False)
        f.curve(fn, a, a + 60, color=HOT, width=1.6, n=900)
        words(c, x0 + 2.85, 5.35, name)
    p, q = f(225, 0), f(260, 0)
    c.brace((p[0], p[1] + 2.75), (q[0], q[1] + 2.75), color="muted")
    words(c, (p[0] + q[0]) / 2, p[1] + 3.3, "35 °C wide")
