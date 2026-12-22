"""F2, Chapter 9, fig:tlc-course-from-plates. The two shares in the flask of the five plates, computed."""

from _f2_09_course import SEEN, TIMES, share

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f2-09-course-from-plates", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="A graph of the share in percent against time in minutes. The starting substance falls from 100 to 40, 16, 6.4 and 2.6 percent, and the product rises to 97.4 percent. A dashed line at 5 percent marks what the eye still sees. The curve crosses it between 90 and 120 minutes.")
def course(c):
    f = ph.Frame(c, (0, 120), (0, 100))
    f.axes("", "", xticks=list(TIMES), yticks=[0, 20, 40, 60, 80, 100], over=(0.06, 0.06))
    c.path(f.pts(range(121), [100 * share(t) for t in range(121)]), color="ink", width=1.5)
    c.path(f.pts(range(121), [100 - 100 * share(t) for t in range(121)]), color="accent", width=1.5)
    c.segment(f(0, 100 * SEEN), f(124, 100 * SEEN), color="muted", width=0.9, dash="dashed")
    for t in TIMES:
        f.point(t, 100 * share(t), color="ink", r=2.4)
        f.point(t, 100 - 100 * share(t), color="accent", r=2.4)
    c.text(f(60, -19), "time (min)", gap=0, size="footnotesize")
    c.text(f(3, 107), "share (percent)", pos="right", gap=0, size="footnotesize")
    c.text(f(52, 32), "starting substance", pos="right", gap=0, size="footnotesize")
    c.text(f(62, 74), "product", pos="right", gap=0, size="footnotesize", color="accent")
    c.text(f(4, 10), "not seen below this line", pos="right", gap=0, size="footnotesize", color="mutedtext")
