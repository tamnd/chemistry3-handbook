"""Q2, Chapter 6, fig:ens-misfit. The misfit in the Gibbs energy of the shift against the temperature: its start and its slope."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, TURN, figure, graph, page, ring, words
from _q2_06_runs import flat_and_tilt, shift

H = 3.0
START, SLOPE, POINTS = flat_and_tilt(shift())
LOW, HIGH = (0, 20) if START > 0 else (-20, 0)


@figure("q2-06-misfit-in-two-parts", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.35, 12.9, 6.6), (0, 1600), (min(LOW, -2), max(HIGH, 2)), [0, 200, 400, 600, 800, 1000, 1200, 1400, 1600], list(range(LOW, HIGH + 1, 5)), "$T$ in K",
              r"$\delta$ in kJ/mol: computed minus tables")
    c.segment(g(0, 0), g(1600, 0), width=1.0)
    c.path([g(0, START), g(1600, START)], color=TURN, width=1.1, dash="dashed")
    c.path([g(0, START), g(1600, START + 1.6 * SLOPE)], color=HYBRID, width=1.4)
    for t, v in POINTS:
        ring(c, g(t, v))
    a = g(60, 0)
    c.arrow(a, (a[0], g(0, START)[1]), color=TURN, width=1.4)
    words(c, a[0] + 0.15, (a[1] + g(0, START)[1]) / 2, rf"{START:.1f} kJ/mol: the energy".replace("-", "$-$"), pos="right", color=TURN)
    b = g(1450, START + 1.45 * SLOPE)
    words(c, b[0], b[1] + (0.5 if START < 0 else 0.5), rf"slope {SLOPE:+.1f} J/(mol K): the entropy".replace("-", "$-$"), pos="left", color=HYBRID)
