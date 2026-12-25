"""P5, Chapter 12, fig:ftr-parts. The raw signal with its parts named."""

from _p5_10 import FULL, GREY, INK, SHAKE, Graph, W, figure, page, say, says
from _p5_12 import STEP, light, np, pairs, signal, way

H = 3.2
RAW = signal(light())


def many(low, high, n=6):
    k = []
    for i in range(low, high, n):
        part = RAW[i:i + n]
        k += sorted((i + int(part.argmin()), i + int(part.argmax())))
    return np.array(k)


@figure("p5-12-spike-and-small-waves", size=(FULL, H), kind="graph",
        alt="Left, the first tenth of a millimetre: a high spike, then slow waves that die away, both marked as belonging to the rod. Right, the way from 0.1 to 6 millimetres, enlarged a thousand times: packets of small waves that belong to the gas, one about every half millimetre.")
def draw(c):
    page(c, FULL, H)
    a = Graph(c, (0.5, 1.1, 4.6, 7.0), (0, 0.1), (-0.55, 1.05))
    b = Graph(c, (5.6, 1.1, W - 0.3, 7.0), (0.1, 6), (-0.8, 0.8))
    near = np.arange(int(0.0101 / STEP) + 1)
    from numpy import interp
    fine = np.linspace(0, near[-1], 8 * near[-1] + 1)
    smooth = np.array([float(np.sum(RAW[near] * np.sinc(t - near)) + np.sum(RAW[near[1:]] * np.sinc(t + near[1:]))) for t in fine])
    assert abs(interp(0, fine, smooth) - RAW[0]) < 1e-6
    keep = way(fine) <= 0.01
    a.line(pairs(10 * way(fine)[keep], smooth[keep]), INK, 1.5)
    k = many(int(0.01 / STEP) + 1, int(0.6 / STEP))
    b.line(pairs(10 * way(k), np.clip(1000 * RAW[k], -0.8, 0.8)), SHAKE, 0.7)
    a.frame((), [(0, "0"), (0.05, "0.05"), (0.1, "0.1")], grid=False)
    b.frame((), [(0.1, "0.1"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5"), (6, "6")], grid=False)
    b.names("difference of the two ways, mm")
    say(c, a.x(0.008), 6.6, "the spike: all colours", pos="right")
    say(c, a.x(0.026), 4.6, ["slow waves:", "the rod"], pos="right")
    say(c, b.x(0.6), 7.35, "small waves: the gas, enlarged a thousand times", pos="right", color=SHAKE)
    says(c, 4.6, 0.3, "calculated")
    c.segment((5.1, 1.1), (5.1, 7.0), color=GREY, width=0.9, dash="dotted")
