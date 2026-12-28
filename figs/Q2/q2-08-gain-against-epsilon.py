"""Q2, Chapter 8, fig:sur-gain-against-epsilon. The gain of a ball of 181 pm against the permittivity. Still twin of gain-against-epsilon."""
from _q2_08 import FULL, HYBRID, born, figure, frame, lines, np, num, page


@figure("q2-08-gain-against-epsilon", size=(FULL, 3.1), kind="graph",
        alt="Gain in kJ/mol against the relative permittivity from 1 to 80. The curve climbs steeply from 0 and then lies almost flat. Points: 191.9 at 2, 307.0 at 5, 345.4 at 10, 364.6 at 20 and 378.9 at 78.4. A dashed line at 383.8 is the largest possible gain.")
def chart(c):
    page(c, FULL, 3.1)
    f = frame(c, (0, 82), (0, 420), (1.5, 1.25, 12.9, 7.1))
    f.axes("", "", xticks=(2, 10, 20, 40, 60, 78.4), xticklabels=("2", "10", "20", "40", "60", "78"), yticks=(0, 100, 200, 300, 400), over=0)
    top = -born(181, 1e12)
    c.path([f(0, top), f(82, top)], color="muted", width=0.9, dash="dashed")
    c.text(f(41, top), r"\strut the largest gain: 383.8", pos="above", gap=2, color="muted", size="footnotesize")
    xs = np.concatenate([np.linspace(1, 6, 120), np.linspace(6.1, 80, 120)])
    c.path(f.pts(xs, [-born(181, x) for x in xs]), color=HYBRID, width=2.0)
    for e, want in ((2, 191.9), (5, 307.0), (10, 345.4), (20, 364.6), (78.4, 378.9)):
        g = -born(181, e)
        assert abs(g - want) < 0.051
        c.point(f(e, g), color=HYBRID, r=2.5)
        c.text(f(e + 0.8 if e < 60 else e - 1, g - 17), r"\strut " + num(want, 1), pos="right" if e < 60 else "left", gap=2)
    lines(c, 7.2, 0.4, "relative permittivity of the liquid")
    lines(c, 0.3, 7.6, "gain, kJ/mol", pos="right", size="footnotesize", color="muted")
