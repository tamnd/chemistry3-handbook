"""S14, Chapter 10, fig:ice-check-read-the-gap. The family of carbon without its first member."""

from _s14 import MARK, page
from _s14_10 import FAMILY, FORMULA, celsius, deg

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("s14-10-check-read-the-gap", size=(WIDE, 2.75), kind="graph",
        alt="A graph with three points: SiH4 at -111 °C in row 3, GeH4 at -88 in row 4, SnH4 at -52 in row 5. In row 2 stands a question mark.")
def gap(c):
    page(c, WIDE, 2.75)
    f = ph.Frame(c, (1.6, 5.7), (-200, 0), box=(1.7, 1.2, 10.3, 6.7))
    for t in range(-200, 1, 25):
        c.segment(f(1.6, t), f(5.7, t), color="light", width=0.8 if t % 50 == 0 else 0.4)
        if t % 50 == 0:
            c.text(f(1.6, t), deg(t), pos="left", size="small")
    c.path([f(1.6, 0), f(1.6, -200), f(5.7, -200)], width=1.0)
    for row in (2, 3, 4, 5):
        c.text((f(row, 0)[0], 0.88), f"row {row}", size="small")
    for row, n, w in zip((3, 4, 5), FAMILY[14][1:], FORMULA[14][1:], strict=True):
        p = f(row, celsius(n))
        c.circle(p, 0.11, color=MARK, fill=MARK, width=0.4)
        c.text((p[0], p[1] + 0.38), w, size="small", halo=True)
    c.segment(f(2, -195), f(2, -10), color="muted", width=0.8, dash="dotted")
    c.text(f(2, -90), "CH$_4$ ?", color=MARK, halo=True)
    c.text((6.0, 0.36), "row of the periodic table", size="small")
