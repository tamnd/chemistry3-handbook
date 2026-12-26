"""T2, Chapter 8, fig:eqs-error-first-one-then-other. Two curves of the temperature while a mixture of half and half boils away."""

from _t2 import HEAT, MOLECULES
from _t2_08 import boils, dot, graph, page, words

from chb.figlib import FULL, figure

def boil_away():
    """The liquid loses vapour of the composition that agrees with it: small steps of the balance (Rayleigh)."""
    x, y, left, out = 0.5, 0.0, 1.0, []
    for k in range(9990):
        if k % 90 == 0:
            out.append((1 - left, boils(x)[0]))
        if k % 30 == 0:
            y = boils(x)[1]
        x, left = x - (y - x) * 0.0001 / left, left - 0.0001
    return out


CURVE = boil_away()
assert round(CURVE[0][1], 1) == 92.1 and all(b[1] >= a[1] for a, b in zip(CURVE, CURVE[1:], strict=False)) and CURVE[-1][1] < 110.7


@figure("t2-08-error-first-one-then-other", size=(FULL, 2.95), kind="graph",
        alt="Two graphs of the temperature against the part that has boiled away. On the left, marked as the idea, the line stays "
            "flat at 80 degrees up to one half and then jumps to 111 degrees. On the right, marked as computed, the curve starts at "
            "92 degrees and climbs all the time toward 111 degrees.")
def views(c):
    page(c, FULL, 2.95)
    T = [80, 90, 100, 110]
    g = graph(c, (1.3, 1.4, 6.1, 5.5), (0, 1), (75, 115), [0, 0.5, 1], T, "part that has boiled away", "temperature in °C")
    f = graph(c, (8.2, 1.4, 13.0, 5.5), (0, 1), (75, 115), [0, 0.5, 1], T, "part that has boiled away", "temperature in °C")
    words(c, 3.7, 6.85, "the idea, which is wrong", colour=HEAT)
    words(c, 10.6, 6.85, "computed", colour=MOLECULES)
    c.path([g(0, 80.1), g(0.5, 80.1), g(0.5, 110.6), g(1, 110.6)], color=HEAT, width=1.8, dash="dashed")
    c.path([f(a, t) for a, t in CURVE], color=MOLECULES, width=1.9)
    dot(c, f(0, CURVE[0][1]), colour=MOLECULES)
