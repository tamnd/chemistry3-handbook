"""Q2, Chapter 8, fig:sur-error-epsilon. The gain against the permittivity: the idea of a straight line, and the formula of Born."""
from _q2_08 import BAD, FULL, GOOD, born, figure, frame, lines, np, page


@figure("q2-08-error-epsilon-proportional", size=(FULL, 3.0), kind="graph",
        alt="Gain in kJ/mol against the relative permittivity from 1 to 80. A red dashed straight line climbs evenly from 0 to 379. A green curve climbs steeply, has 192 at a permittivity of 2 and 374 at 40, and then lies almost flat. At 40 the line has half of the gain of water.")
def chart(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 82), (0, 420), (1.5, 1.25, 12.9, 6.7))
    f.axes("", "", xticks=(1, 20, 40, 60, 78.4), xticklabels=("1", "20", "40", "60", "78"), yticks=(0, 100, 200, 300, 400), over=0)
    top = -born(181)
    xs = np.concatenate([np.linspace(1, 6, 120), np.linspace(6.1, 78.4, 120)])
    c.path(f.pts(xs, [-born(181, x) for x in xs]), color=GOOD, width=2.0)
    c.path([f(1, 0), f(78.4, top)], color=BAD, width=1.8, dash="dashed")
    for x, y, col in ((40, -born(181, 40), GOOD), (40, top * 39 / 77.4, BAD), (78.4, top, GOOD)):
        c.point(f(x, y), color=col, r=2.6)
    assert round(-born(181, 40)) == 374 and round(top) == 379
    c.text(f(40, 374), r"\strut ball of Born: 374", pos="above", gap=4, color=GOOD)
    c.text(f(41.5, 180), r"\strut straight line: 191", pos="right", gap=3, color=BAD)
    lines(c, 7.2, 0.4, "relative permittivity of the liquid")
    lines(c, 0.3, 7.25, "gain, kJ/mol", pos="right", size="footnotesize", color="muted")
