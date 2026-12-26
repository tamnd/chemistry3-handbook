"""P7, Chapter 10, fig:duk-one-shape-for-all. The curve in steps without a unit."""

from _p7 import STRUT, page
from _p7_10 import draw, names, scan, spot, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p7-10-one-shape-for-all", size=(FULL, 3.1), kind="graph",
        alt="A duck on two axes without units, from minus 8 to 8 steps past the middle. The first peak has the height 0.446 and stands 1.11 steps past the middle. The second peak points down to minus 0.31 at minus 1.16 steps.")
def shape(c):
    page(c, FULL, 3.1)
    curve, n = scan()
    f = ph.Frame(c, (-8, 8), (-0.4, 0.5), box=(1.5, 1.25, 12.6, 6.7))
    f.axes("", "", "", "", xticks=range(-8, 9, 2), yticks=(-0.4, -0.2, 0, 0.2, 0.4), over=0.12)
    names(c, f, r"steps of $RT/zF$ past the middle", r"current in steps of $zFc^*\sqrt{zFvD/RT}$", down=0.85, up=0.2)
    zero(c, f)
    draw(c, f, curve, n)
    c.segment(f(1.11, 0), f(1.11, 0.4463), color="muted", width=0.9, dash="dashed")
    c.segment(f(-8, 0.4463), f(1.11, 0.4463), color="muted", width=0.9, dash="dashed")
    spot(c, f, 1.11, 0.4463)
    c.text(f(-7.8, 0.4463), "0.446", pos=45, gap=3)
    c.text(f(1.11, 0), "1.11", pos=135, gap=3)
