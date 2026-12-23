"""P3, Chapter 7, fig:pot-humidity-scale. The humidity of the air as an energy of the water in it, at 25 °C."""

from _p3 import page
from _p3_07 import GIBBS, WATER, log_mu, minus, tint, words

from chb.figlib import BACK, FULL, figure

COLOURS = "real"
PLACES = ((0.10, "a desert at noon"), (0.50, "a living room"), (0.753, "above saturated salt water"), (1.0, "fog, and liquid water"))
assert [round(log_mu(h), 2) for h, _ in PLACES] == [-5.71, -1.72, -0.7, 0.0]
TICKS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0)


@figure("p3-07-humidity-scale", size=(FULL, 3.4), kind="graph",
        alt="A vertical scale of energy from 0 to minus 6 kJ/mol with the humidity beside it. 100 percent is at 0, 90 at minus "
            "0.26, 50 at minus 1.72, 10 at minus 5.71. Four places are marked: a desert at 10 percent, a living room at 50, "
            "the air above saturated salt water at 75.3 with minus 0.70, and fog at 100.")
def humidity(c):
    page(c, FULL, 3.4)
    k, top = 1.18, 7.75
    x = 4.2

    def y(m):
        return top + k * m

    c.path([(x, y(-6.1)), (x + 0.5, y(-6.1)), (x + 0.5, top), (x, top)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
    c.arrow((x, y(-6.2)), (x, top + 0.5), color=GIBBS, width=1.1)
    c.text((x - 0.15, top + 0.5), "$\\mu - \\mu_\\mathrm{water}$ in kJ/mol", pos="left", color=GIBBS, gap=1)
    for m in range(0, -7, -1):
        c.segment((x - 0.12, y(m)), (x, y(m)), color=GIBBS, width=0.8)
        c.text((x - 0.12, y(m)), minus(m, 0) if m else "0", pos="left", size="footnotesize", gap=2)
    words(c, (x + 0.65, top + 0.5), "humidity", pos="right", gap=0)
    for h in TICKS:
        c.segment((x + 0.5, y(log_mu(h))), (x + 0.72, y(log_mu(h))), width=0.8)
        if h not in (0.9, 0.8):
            c.text((x + 0.72, y(log_mu(h))), f"{100 * h:.0f}", pos="right", size="footnotesize", gap=2)
    for h, name in PLACES:
        m = y(log_mu(h))
        c.segment((x + 1.45, m), (x + 2.0, m), color=WATER, width=1.6)
        words(c, (x + 2.0, m), name + (f", {minus(log_mu(h), 2)}" if h < 1 else ""), pos="right", gap=3)
