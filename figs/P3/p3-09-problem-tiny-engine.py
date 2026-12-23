"""P3, Chapter 9, fig:ice-problem-engine. The small loop of Clapeyron in the plane of pressure and volume."""

from _p3_09 import HEAT, ICE, WORK, page, tint, words

from chb.figlib import WIDE, figure


@figure("p3-09-problem-tiny-engine", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Pressure against volume. A flat upper line goes to the right at temperature T, a flat lower line comes back at T minus dT. Two short steep lines close the loop. Its height is dp and its width is the change of volume of boiling.")
def loop(c):
    page(c, WIDE, 2.9)
    c.arrow((1.2, 1.0), (10.4, 1.0), color="ink", width=1.2)
    c.arrow((1.2, 1.0), (1.2, 6.8), color="ink", width=1.2)
    words(c, 9.4, 0.5, "volume", "mutedtext")
    words(c, 0.1, 7.05, "pressure", "mutedtext", pos="right")
    a, b, d, e = (2.3, 5.0), (8.7, 5.0), (9.1, 3.6), (2.2, 3.6)
    c.path([a, b, d, e], closed=True, fill=tint(WORK, 0.82), color=None)
    c.arrow(a, b, color=HEAT, width=2.6)
    c.arrow(d, e, color=ICE, width=2.6)
    c.arrow(b, d, color="ink", width=1.6)
    c.arrow(e, a, color="ink", width=1.6)
    words(c, 5.5, 5.45, r"boiling at $T$", HEAT)
    words(c, 5.5, 3.1, r"back to liquid at $T-\mathrm{d}T$", ICE)
    words(c, 5.6, 4.3, "work of one round", WORK)
    c.path([(8.8, 5.0), (9.75, 5.0)], color="muted", width=0.8, dash="dashed")
    c.path([(9.2, 3.6), (9.75, 3.6)], color="muted", width=0.8, dash="dashed")
    c.arrow((9.6, 3.6), (9.6, 5.0), color="ink", width=1.0, both=True)
    words(c, 9.8, 4.3, r"$\mathrm{d}p$", pos="right")
    c.arrow((2.3, 1.8), (8.7, 1.8), color="ink", width=1.0, both=True)
    words(c, 5.5, 2.15, r"$\Delta_{\mathrm{vap}}V$")
    for x, y in ((2.3, 3.6), (8.7, 5.0)):
        c.path([(x, 1.7), (x, y)], color="muted", width=0.8, dash="dashed")
