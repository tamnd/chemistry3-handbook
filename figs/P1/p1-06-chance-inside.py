"""P1, Chapter 6, fig:orb-chance-inside. The share of the dots inside a ball around the nucleus, against its radius."""

from _p1_06 import A0
from _p1_06b import TEAL
from _p1_06c import inside

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("p1-06-chance-inside", size=(WIDE, 2.5), kind="graph", aspect="auto",
        alt="A curve that climbs from zero to nearly 100 percent: the share of the dots inside a ball, against the radius of "
            "the ball from 0 to 300 picometres. Marks: 32 percent at 53, 76 percent at 106, 90 percent at 141 and 99 percent "
            "at 222 picometres. It comes close to 100 percent and does not reach it.")
def chance_inside(c):
    f = ph.Frame(c, (0, 300), (0, 100), box=(0, 0, 8.8, 4.1))
    f.axes("", "", xticks=(0, 50, 100, 150, 200, 250, 300), yticks=(0, 25, 50, 75, 100))
    f.curve(lambda r: 100 * inside(r), 0, 300, color=TEAL, width=1.7)
    for r, words, pos in ((A0, "32 percent within 53 pm", "right"), (2 * A0, "76 percent within 106 pm", "right"),
                          (140.8, "90 percent within 141 pm", "left"), (222, "99 percent within 222 pm", "below")):
        p = f(r, 100 * inside(r))
        c.points([p], color="ink", r=2.2)
        c.text(p if r != 2 * A0 else f(r + 2, 69), words, pos=pos, gap=6, size="footnotesize")
    c.text((4.4, -0.42), "radius of the ball in pm", pos="below", gap=3)
    c.text((0, 4.25), "share of the dots in percent", pos="above right", gap=4)
