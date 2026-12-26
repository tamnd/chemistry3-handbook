"""P5, Chapter 12, fig:ftr-gas-or-not. A piece of the raw signal with the gas and without it."""

from _p5_10 import FULL, GREY, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import STEP, light, np, pairs, signal, way

H = 3.1
GAS, EMPTY = signal(light(True)), signal(light(False))
LOW, HIGH = int(0.03 / STEP), int(0.24 / STEP)


def many(y, n=4):
    k = []
    for i in range(LOW, HIGH, n):
        part = y[i:i + n]
        k += sorted((i + int(part.argmin()), i + int(part.argmax())))
    return np.array(k)


@figure("p5-12-gas-in-the-small-waves", size=(FULL, H), kind="graph",
        alt="Two lines from 0.3 to 2.4 millimetres of the way. The upper one, with hydrogen chloride, has four packets of waves, at about 0.5, 1.1, 1.7 and 2.2 millimetres, between 300 and 800 millionths high. The lower one, without gas, is flat.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (1.5, 3.0, W - 0.3, 6.9), (0.3, 2.4), (-800, 800))
    b = Graph(c, (1.5, 1.05, W - 0.3, 2.5), (0.3, 2.4), (-300, 300))
    k = many(GAS)
    a.line(pairs(10 * way(k), 1e6 * GAS[k]), SHAKE, 0.8)
    e = many(EMPTY, 12)
    b.line(pairs(10 * way(e), 1e6 * EMPTY[e]), GREY, 1.4)
    a.frame([(-500, "−500"), (0, "0"), (500, "500")], (), grid=True)
    b.frame([(0, "0")], [(v, f"{v:g}") for v in (0.5, 1, 1.5, 2)], grid=False)
    a.names(y="signal, millionths of the spike")
    b.names("difference of the two ways, mm")
    say(c, W - 0.4, 6.75, "with hydrogen chloride", pos="left", color=SHAKE)
    say(c, W - 0.4, 2.35, "without gas", pos="left", color=GREY)
    says(c, 5.0, 0.25, "calculated")
