"""F1, Chapter 13, fig:num-prob-roots. Three graphs of a difference, with one positive root, with three, and with a root that is only touched."""

from _f1_13 import MINUS

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVES = (("A", lambda x: 0.16 * (x - 3.1) * (x + 0.7) * (x + 1.6)), ("B", lambda x: 0.62 * (x - 0.8) * (x - 2.2) * (x - 4.2)), ("C", lambda x: 0.75 * (x - 2.4) ** 2))


@figure("f1-13-prob-roots", size=(FULL, 2.4), kind="graph",
        alt="Three curves above and below a level line. The horizontal axes go from -2 to 5. A crosses the line at -1.6, at -0.7 and at 3.1. B crosses it at 0.8, at 2.2 and at 4.2. "
            "C comes down to the line at 2.4, touches it and goes up again.")
def roots(c):
    for i, (name, g) in enumerate(CURVES):
        f = ph.Frame(c, (-2, 5), (-3, 3), box=(7.2 * i, 0, 7.2 * i + 6.1, 5.2))
        f.axes("x", "", "", "", xticks=(-2, 0, 2, 4), yticks=(), over=0.2)
        c.path([f(-2, 0), f(5, 0)], width=0.8)
        c.path([f(0, -3), f(0, 3)], width=0.5, color="muted", dash="dashed")
        xs = [-2 + 0.02 * k for k in range(351)]
        c.curve([f(x, g(x)) for x in xs if abs(g(x)) <= 3], color=MINUS, width=1.8)
        c.text(f(-1.6, 2.6), rf"\textbf{{{name}}}", gap=0)
    c.view(-0.4, 21.2, -0.9, 6.0)
