"""S13, Chapter 12, fig:dec-alpha-leaves. Radon-222 loses two protons and two neutrons and becomes polonium-218."""

from _s13 import page
from _s13_12 import ALPHA, alpha, nucleus

from chb.figlib import FULL, figure

assert 222 - 4 == 218 and 86 - 2 == 84


@figure("s13-12-alpha-leaves", size=(FULL, 1.75), kind="particles",
        alt="A nucleus of radon-222 with 86 protons and 136 neutrons. An arrow leads to a nucleus of polonium-218 with 84 protons "
            "and 134 neutrons. A packet of two protons and two neutrons, the alpha particle, flies away to the right.")
def leaves(c):
    page(c, FULL, 1.75)
    r, y = 0.082, 2.55
    a = nucleus(c, 1.9, y, 86, 136, r)
    c.text((1.9, 0.85), "radon-222")
    c.text((1.9, 0.35), "86 protons", size="footnotesize")
    c.arrow((1.9 + a + 0.25, y), (5.1, y), color="ink", width=1.0)
    b = nucleus(c, 6.7, y, 84, 134, r)
    c.text((6.7, 0.85), "polonium-218")
    c.text((6.7, 0.35), "84 protons", size="footnotesize")
    c.arrow((6.7 + b + 0.2, y), (10.6, y), color=ALPHA, width=1.4)
    alpha(c, 11.3, y, 0.2)
    c.text((11.3, 0.85), "alpha particle", color=ALPHA)
    c.text((11.3, 0.35), "2 protons, 2 neutrons", size="footnotesize")
    c.text((11.3, 3.4), "drawn larger", size="footnotesize", color="muted")
