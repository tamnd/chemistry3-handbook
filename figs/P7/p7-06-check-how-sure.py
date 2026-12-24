"""P7, Chapter 6, fig:ent-check-how-sure. One wrong reading in three places, without the names."""

from _p7 import STRUT, page
from _p7_06 import FOUR, POINTS, bar, fit, four, minus

from chb.figlib import FULL, figure, tint


def moved(t):
    """By how many percent the size of each quantity grows, when the voltage at t is 1 mV too high."""
    new = four(fit({**POINTS, t: POINTS[t] + 1}))
    return [100 * (n / o - 1) for n, o in zip(new, FOUR, strict=True)]


CASES = (("A", moved(0)), ("B", moved(60)), ("C", moved(30)))
assert [[round(v, 1) for v in m] for _, m in CASES] == [[0.0, 1.7, 0.8, -15.6], [0.0, -0.3, -0.2, -15.6], [0.1, -0.4, -0.2, 9.9]]


@figure("p7-06-check-how-sure", size=(FULL, 2.6), kind="graph",
        alt="Three groups of four bars, in percent. A: Gibbs energy 0, entropy plus 1.7, heat plus 0.8, heat capacity minus 15.6. B: 0, minus 0.3, minus 0.2, minus 15.6. C: plus 0.1, minus 0.4, "
            "minus 0.2, plus 9.9.")
def cases(c):
    page(c, FULL, 2.6)
    zero, k = 3.55, 0.135
    for n, (name, values) in enumerate(CASES):
        x = 0.6 + 4.35 * n
        c.text((x + 1.75, 6.1), STRUT + f"case {name}")
        c.segment((x - 0.1, zero), (x + 3.6, zero), width=0.9)
        for j, (v, sign) in enumerate(zip(values, (r"$\Delta G$", r"$\Delta S$", r"$\Delta H$", r"$\Delta C_p$"), strict=True)):
            a = x + 0.9 * j
            bar(c, a + 0.1, zero, a + 0.7, zero + k * v, "accent" if j == 3 else "ink", tint("accent" if j == 3 else "ink", 0.5))
            c.text((a + 0.4, zero + k * v), STRUT + ("0" if abs(v) < 0.05 else minus(v, "+.1f")), pos="above" if v >= 0 else "below", gap=3)
            c.text((a + 0.4, 0.42 if j < 3 else 0.36), sign)
