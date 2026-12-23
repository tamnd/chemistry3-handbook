"""P3, Chapter 12, fig:ext-q-and-k. Three mixtures of the water-gas reaction on one axis."""

import math

from _p3_12 import GIBBS, LEFT, RIGHT, constant, dot, page, ph, rt, shift, signed, words

from chb.figlib import FULL, figure

COLOURS = "real"
K = math.log(constant(shift(1000), 1000))
MIXTURES = ((2 * math.log(0.1 / 0.9), "0.45, 0.45, 0.05, 0.05", -39.6), (2 * math.log(0.4 / 0.6), "0.3, 0.3, 0.2, 0.2", -9.8),
            (math.log(16), "0.1, 0.1, 0.4, 0.4", 20.0))
for _q, _, _g in MIXTURES:
    assert abs(rt(1000) * (_q - K) - _g) < 0.05


@figure("p3-12-q-and-k-on-one-line", size=(FULL, 2.7), kind="graph",
        alt="An axis with ln Q from minus 6 to 4 and a line at ln K, 0.36. Three mixtures lie at minus 4.4, minus 0.8 and plus 2.8. "
            "From each an arrow points to K. Their Gibbs energies of reaction are minus 39.6, minus 9.8 and plus 20.0 kJ/mol.")
def q_and_k(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-6, 4), (0, 1), box=(0.9, 1.0, 11.7, 6.2))
    c.arrow(f(-6, 0), f(4.25, 0), width=0.9)
    for v in range(-6, 5):
        c.tick(f(v, 0), (0, 1))
        c.label(f(v, 0), f"{v}".replace("-", "−"), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(f(4.25, 0), "$\\ln Q_\\mathrm{r}$", pos="right", gap=3)
    c.segment(f(K, 0), f(K, 1.03), color=GIBBS, width=1.6)
    c.text(f(K, 1.03), "$\\ln K = 0.36$", pos="above", color=GIBBS, gap=3)
    for k, (q, p, g) in enumerate(MIXTURES):
        y = (0.82, 0.5, 0.18)[k]
        colour = RIGHT if q < K else LEFT
        dot(c, f(q, y), colour, r=0.12)
        s = 1 if q < K else -1
        c.arrow(f(q, y) + (0.16 * s, 0), f(K, y) - (0.06 * s, 0), color=colour, width=1.6)
        c.text(f(q, y) + (0, 0.34), f"$\\Delta G = {signed(g)}$".replace("−", "-"), color=colour)
        words(c, f(q, y) - (0, 0.34), p, color="mutedtext", size="footnotesize")
    c.text((0.9, 6.55), "pressures in bar: $\\mathrm{CO}$, $\\mathrm{H_2O}$, $\\mathrm{CO_2}$, $\\mathrm{H_2}$", pos="right", color="mutedtext", gap=0)
