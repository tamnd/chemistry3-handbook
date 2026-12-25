"""P5, Chapter 2, fig:jmp-spring-steps. The bell times the place is state 1, and the doors on the ladder of the spring."""

from _p5_02 import (
    FULL,
    GREY,
    SHAKE,
    Frame,
    figure,
    math,
    page,
    say,
    says,
    shaded,
    spring,
)

H = 2.9


@figure("p5-02-spring-joins-neighbours", size=(FULL, H), kind="graph",
        alt="Left: the bell of state 0, times a straight line for the place, equals a valley at the left and a hill at the right, which is state 1. Right: a ladder with five rungs at equal distances, and arrows with two heads only between neighbours. A long arrow from 0 to 2 is crossed out.")
def draw(c):
    page(c, FULL, H)
    for q in (-1.5, 0.3, 2.0):
        assert abs(q * spring(0, q) - math.sqrt(0.5) * spring(1, q)) < 1e-12
    for k, (name, g, top) in enumerate((("state 0", lambda q: spring(0, q), 0.85), ("the place", lambda q: q, 3.4), ("state 1, up to a number", lambda q: q * spring(0, q), 0.55))):
        y0 = 5.0 - 1.95 * k
        f = Frame(c, (-3.4, 3.4), (-top, top), (1.0, y0, 6.4, y0 + 1.5))
        c.segment(f(-3.4, 0), f(3.4, 0), color=GREY, width=0.6)
        c.segment(f(0, -top), f(0, top), color="light", width=0.8, dash="dashed")
        shaded(c, f, g, -3.4, 3.4, width=1.4)
        say(c, 1.0, y0 + 1.72, name, color="mutedtext")
        if k:
            say(c, 0.4, y0 + 0.75, "×" if k == 1 else "=", pos="center", size="Large")
    x0, x1 = 8.6, 12.2
    for v in range(5):
        y = 1.6 + 1.15 * v
        c.segment((x0, y), (x1, y), width=1.6)
        say(c, x1 + 0.15, y, f"${v}$", size="normalsize")
        if v:
            c.arrow((x0 + 0.8, y - 1.1), (x0 + 0.8, y - 0.05), color=SHAKE, width=1.5, both=True)
    say(c, x0 + 1.0, 1.6 + 1.15 * 3.5, "open", color=SHAKE)
    c.arrow((x0 + 2.4, 1.65), (x0 + 2.4, 3.85), color=GREY, width=1.1, dash="dotted", both=True)
    c.segment((x0 + 2.2, 2.0), (x0 + 2.6, 2.4), color="#BE123C", width=1.7)
    c.segment((x0 + 2.2, 2.4), (x0 + 2.6, 2.0), color="#BE123C", width=1.7)
    say(c, x0 + 2.65, 2.2, "closed", color="#BE123C")
    say(c, x0 + 1.8, 6.75, "the ladder of the spring", pos="center", color="mutedtext")
    says(c, 13.3, 0.35, "calculated")
