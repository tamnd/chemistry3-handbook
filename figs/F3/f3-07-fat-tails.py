"""F3, Chapter 7, fig:rep-fat-tails. The bell, and Student's curve for four readings."""

from _f3_07 import MEAN, READ, bell, held, inside, student, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert round(100 * (1 - held(2, 3))) == 14 and round(200 * (1 - inside(2))) == 5


@figure("f3-07-fat-tails", size=(WIDE, 2.7), aspect="auto", kind="graph",
        alt="Two curves with their top at zero, from minus 6 to 6. The bell is higher in the middle and almost zero beyond 3. The curve "
            "for four readings is lower in the middle and higher outside 2, and its two tails beyond 2 are filled.")
def fat_tails(c):
    f = ph.Frame(c, (-6, 6), (0, 0.42))
    f.axes("", "", xticks=range(-6, 7, 2), yticks=[], over=(0.1, 0), grid=False, yat=0)
    n = 160
    for sign in (-1, 1):
        xs = [2 + 4 * k / 60 for k in range(61)]
        c.polygon([f(sign * 2, 0), *[f(sign * x, student(x, 3)) for x in xs], f(sign * 6, 0)], fill=tint(MEAN, 0.6), width=0)
    c.path([f(x, bell(x)) for x in (-6 + 12 * k / n for k in range(n + 1))], color=READ, width=0.9)
    c.path([f(x, student(x, 3)) for x in (-6 + 12 * k / n for k in range(n + 1))], color=MEAN, width=1.7)
    c.text(f(1.0, 0.34), "the bell: 5 percent beyond ± 2", pos="right", gap=0, color=READ)
    c.text(f(2.1, 0.13), "four readings:", pos="right", gap=0, color=MEAN)
    c.text(f(2.1, 0.095), "14 percent beyond ± 2", pos="right", gap=0, color=MEAN)
    c.text(f(6, -0.09), "error of the mean, in units of its own u", pos="left", gap=0)
