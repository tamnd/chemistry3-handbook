"""An invented conductivity line with a bend, for a problem."""

from _m2_vac import *

COLD, HOT, BEND = 0.70, 1.70, 1.25                     # eV, eV, 1000/T


def line(x):
    """The logarithm to the base ten of the conductivity times the temperature, zero at 1000 K."""
    slope = lambda e: e / KB / 1000 / math.log(10)
    return -slope(HOT) * (min(x, BEND) - 1.0) - slope(COLD) * (max(x, BEND) - BEND)


@figure("m2-09-problem-bend", size=(3.96, 2.9), aspect="auto", kind="graph",
        alt="The logarithm of the conductivity times the temperature against 1000 divided by the temperature. From 0 at 1.0 the line falls steeply to minus 2.14 at 1.25. There it has a bend, and then it falls more slowly to minus 4.79 at 2.0. Points stand at 1.0, 1.25 and 2.0.")
def bend(c):
    page(c, 3.96, 2.9)
    at = plot(c, 1.35, 1.3, 8.2, 5.1, (0.95, 2.05), (-5.5, 0.5), [1.0, 1.25, 1.5, 1.75, 2.0], [-5, -4, -3, -2, -1, 0], "1000/$T$, with $T$ in K", r"$\log_{10}(\kappa T)$, 0 at 1000 K", ywords=["$-5$", "$-4$", "$-3$", "$-2$", "$-1$", "0"], below=0.85)
    c.path([at(x, line(x)) for x in (1.0, BEND, 2.0)], color=BLUE, width=2.2)
    for x in (1.0, BEND, 2.0):
        p = at(x, line(x))
        c.circle(p, 0.1, fill="white", color=BLUE, width=1.6)
        words(c, p[0] + (0.2 if x < 2 else -0.2), p[1] + (0.25 if x < 2 else -0.3), f"${line(x):.2f}$" if x > 1 else "0", "right" if x < 2 else "left")
    note(c, 1.35, 0.42, "invented", "right")
