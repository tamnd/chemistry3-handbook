"""O1, Chapter 12, fig:rad-four-chlorines. A model of the shares of the five products, when every hydrogen is as easy as the next."""

from math import comb

from _o1_12 import CL, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
NAMES = ("CH_4", "CH_3Cl", "CH_2Cl_2", "CHCl_3", "CCl_4")


def model(n):
    """The shares in percent of the molecules with 0 to 4 chlorine atoms, for n chlorine atoms on each carbon atom on average."""
    p = n / 4
    return [100 * comb(4, k) * p ** k * (1 - p) ** (4 - k) for k in range(5)]


@figure("o1-12-four-chlorines-in-turn", size=(FULL, H), aspect="auto", kind="graph",
        alt="Four bars of one length, for 0.5, 1, 2 and 3 chlorine atoms on each carbon atom. Every bar is cut into the shares of the molecules with "
            "0, 1, 2, 3 and 4 chlorine atoms. For 1 chlorine atom on each carbon the shares are 32, 42, 21, 5 and 0 percent.")
def four_chlorines(c):
    page(c, FULL, H)
    x0, k = 2.7, 0.1035
    shade = [tint(CL, v) for v in (0.95, 0.75, 0.52, 0.28, 0.0)]
    for i, name in enumerate(NAMES):
        x = 2.75 + 2.1 * i
        c.rounded_rect(x, 6.05, x + 0.4, 6.4, 0.05, fill=shade[i], color="ink", width=0.6)
        c.label((x + 0.55, 6.22), r"\mathrm{%s}" % name, pos="right")
    for r, n in enumerate((0.5, 1, 2, 3)):
        y, x = 5.1 - 1.05 * r, x0
        for i, v in enumerate(model(n)):
            c.polygon([(x, y - 0.32), (x + k * v, y - 0.32), (x + k * v, y + 0.32), (x, y + 0.32)], fill=shade[i], color="ink", width=0.6)
            if v > 4:
                words(c, x + k * v / 2, y, "%.0f" % v, "white" if i > 2 else "ink")
            x += k * v
        words(c, 2.4, y, "%g" % n, pos="left")
    words(c, 0.15, 5.85, "Cl for each C", pos="right")
    for v in range(0, 101, 25):
        c.segment((x0 + k * v, 1.45), (x0 + k * v, 1.33), color="ink", width=0.8)
        words(c, x0 + k * v, 1.05, str(v))
    c.segment((x0, 1.45), (x0 + 100 * k, 1.45), color="ink", width=0.9)
    words(c, x0 + 50 * k, 0.45, "share in percent")
