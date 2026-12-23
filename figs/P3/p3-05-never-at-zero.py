"""P3, Chapter 5, fig:low-steps. Cooling with a magnet, for a model salt of magnets with two directions: S = R (ln(2 cosh x) - x tanh x)."""

import math

from _p3_05 import ENTROPY, HEAT, WORK, R, curve, draw, page, physics, top, words

from chb.figlib import FULL, figure

OFF, ON = 0.25, 0.5                                               # the energy of a small magnet over k, in kelvin


def entropy(T, field):
    x = field / T if T > 1e-9 else 1e9
    if x > 300:
        return 0.0
    return R * (math.log(2 * math.cosh(x)) - x * math.tanh(x))


@figure("p3-05-never-at-zero", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Entropy against temperature with two curves that start together at zero. Without a field the entropy is higher. Stairs go down at 1 K, left to one half, down, left to one quarter, down, left to one "
            "eighth, and so on. The steps get smaller and never reach zero.")
def stairs(c):
    page(c, FULL, 3.1)
    f = physics.Frame(c, (0, 1.2), (0, 6.2), box=(0.9, 1.4, 12.9, 7.0))
    f.axes("", "", "", "", xticks=(0, 0.125, 0.25, 0.5, 1), xticklabels=("0", r"$\frac{1}{8}$", r"$\frac{1}{4}$", r"$\frac{1}{2}$", "1"), yticks=(0, 2, 4, 6))
    c.segment(tuple(f(0, R * math.log(2))), tuple(f(1.18, R * math.log(2))), color="muted", width=0.8, dash="dashed")
    words(c, *(f(0.02, R * math.log(2)) + (0, 0.27)), r"$R\ln 2$", "mutedtext", pos="right")
    draw(c, f, curve(lambda T: entropy(T, OFF), 0, 1.18), HEAT)
    draw(c, f, curve(lambda T: entropy(T, ON), 0, 1.18), WORK)
    T = 1.0
    for k in range(4):
        a, b, d = f(T, entropy(T, OFF)), f(T, entropy(T, ON)), f(T / 2, entropy(T / 2, OFF))
        assert abs(entropy(T, ON) - entropy(T / 2, OFF)) < 1e-9
        if k < 3:
            c.arrow(tuple(a), tuple(b), color="ink", width=1.6)
            c.arrow(tuple(b), tuple(d), color="ink", width=1.6)
        T /= 2
    c.arrow(tuple(f(0.72, 2.35)), tuple(f(0.72, 1.55)), color="ink", width=1.6)
    words(c, *(f(0.72, 1.95) + (0.25, 0)), "the field goes on, heat leaves", pos="right", size="footnotesize")
    c.arrow(tuple(f(0.755, 0.85)), tuple(f(0.685, 0.85)), color="ink", width=1.6)
    words(c, *(f(0.72, 0.85) + (0.4, 0)), "the field goes off, no heat", pos="right", size="footnotesize")
    words(c, *f(1.1, 5.98), "field off", HEAT)
    words(c, *f(1.09, 4.35), "in the field", WORK)
    assert ENTROPY
    top(c, 7.5, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 6.9, 0.3, "temperature in K")
