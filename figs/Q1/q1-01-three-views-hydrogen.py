"""Q1, Chapter 1, fig:col-three-views. A balloon, an electron cloud, and two costs with one sum."""

from _q1 import GREY, KINETIC, POTENTIAL, STRUT, page, tint
from _q1_01 import cloud, nucleus, two_costs

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("q1-01-three-views-hydrogen", size=(FULL, 2.45), kind="three-views", aspect="auto",
        alt="Three views of hydrogen. Left, a balloon on a string. In the middle, a cloud of dots around a small nucleus, with a bar of "
            "53 picometres. Right, on a page, the sum of two costs, and below it a curve with one lowest place at 53 picometres.")
def three_views(c):
    page(c, FULL, 2.45)
    for x0, head in ((0.1, "what you see"), (4.65, "what the electron does"), (9.2, "what the page says")):
        c.rounded_rect(x0, 0.1, x0 + 4.2, 5.4, 0.15, color=tint(GREY, 0.5), width=0.8)
        c.text((x0 + 2.1, 5.72), STRUT + head, pos="center")
    red = "#DC2626"
    ph.ellipse(c, (2.2, 3.55), 1.02, 1.25, fill=tint(red, 0.55), color=red, width=1.1)
    c.polygon([(2.2, 2.32), (2.05, 2.12), (2.35, 2.12)], fill=tint(red, 0.55), color=red, width=1.0)
    c.path([(2.2, 2.12), (2.3, 1.6), (2.1, 1.1), (2.2, 0.75)], color=GREY, width=0.9, smooth=True)
    c.path([(1.6, 4.1), (1.75, 4.4), (1.98, 4.56)], color="white", width=1.8)
    p, a = (6.75, 3.25), 0.62
    cloud(c, p, a, n=620, seed=3, out=2.9)
    nucleus(c, p, 0.07, sign=False)
    ph.dimension(c, (6.75, 1.05), (6.75 + a, 1.05), None)
    c.text((6.75 + a + 0.1, 1.05), "53 pm", pos="right", gap=3, size="footnotesize")
    c.text((6.75, 0.5), "simulated places", pos="center", size="footnotesize", color=GREY)
    c.label((11.3, 4.75), r"E(r) = \frac{\hbar^2}{2m_\mathrm{e}r^2} - \frac{e^2}{4\pi\varepsilon_0 r}", pos="center")
    f = ph.Frame(c, (0, 210), (-34, 34), box=(9.75, 0.75, 13.0, 3.95))
    f.axes("", "", xticks=(), yticks=(), grid=False, xat=0)
    two_costs(c, f, 34, 205)
    c.text(f(120, 9), "price", pos="center", color=KINETIC, size="footnotesize")
    c.text(f(105, -25), "pull", pos="center", color=POTENTIAL, size="footnotesize")
    c.segment(f(52.9, 0), f(52.9, -13.6), color=GREY, width=0.7, dash="dotted")
    c.points([f(52.9, -13.6)], color="ink", r=2.2)
    c.text((11.3, 0.42), "lowest at 53 pm", pos="center", size="footnotesize")
