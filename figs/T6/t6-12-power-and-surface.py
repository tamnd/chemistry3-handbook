"""T6, Chapter 12, Section 12.5. What stronger stirring brings."""

from _t6 import LINE, TANK, curve, mark, page, plot, says, words

from chb.figlib import FULL, MARK, figure

H = 2.75


@figure("t6-12-power-and-surface", size=(FULL, H), kind="graph",
        alt="The product of transfer coefficient and surface against the power of the stirrer in each cubic metre. The curve climbs and bends. At 1000 watts it is 0.041, at 2000 it is 0.054, at 4000 it is 0.072, and at 9000 it is 0.099 for each second.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 12.4, 5.7), (0, 10000), (0, 0.12), (0, 2000, 4000, 6000, 8000, 10000), (0, 0.04, 0.08, 0.12), xlabel="power of the stirrer, W in each cubic metre", ylabel=r"$k_\mathrm{m}a$, 1/s", grid=True, tick=lambda v: f"{v:,}" if v > 9999 else str(v))
    f = lambda p: 0.026 * p ** 0.4 * 0.010 ** 0.5  # noqa: E731
    curve(c, at, f, 0, 10000, colour=TANK, width=2.6, n=300)
    for p in (1000, 2000, 4000, 9000):
        mark(c, *at(p, f(p)), colour=TANK)
        words(c, at(p, 0)[0] + 0.15, at(0, f(p))[1] - 0.3, f"{f(p):.3f}", pos="right")
    words(c, at(6000, 0)[0], at(0, 0.030)[1], ["Twice the power gives only", "a third more."])
    c.path([(at(4000, 0)[0], 1.9), (at(8000, 0)[0], 1.9)], arrow="->", color=LINE, width=1.2)
    says(c, 13.35, 0.2, "model, a published fit for pure water, gas at 0.010 m/s")
