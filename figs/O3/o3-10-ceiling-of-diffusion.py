"""O3, Chapter 10, fig:may-ceiling. Eleven constants of DABCO, the straight line of the equation and the curve with the limit."""

from _o3_10 import GREY, IN, OUT, at, dots, math, page, partner, plot, points, spot, words

from chb.figlib import FULL, figure

H = 3.2
PAIR, TOP = partner("DABCO", "acetonitrile"), 9.85


def bent_line(e):
    return -math.log10(10 ** -at(PAIR, e) + 10 ** -TOP)


@figure("o3-10-ceiling-of-diffusion", size=(FULL, H), kind="graph",
        alt="Eleven points of lg k against E. From E = -8.8 to about -7 they lie on a straight line. Then they bend and end near 9.8, while the straight line goes on to 15.7 at "
            "E = 3.6. A thin curve follows the bend a little above the points.")
def ceiling(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 12.4, 7.1), (-10, 5), (6, 16), range(-10, 6, 2), range(6, 17, 2))
    c.segment(spot(f, -10, TOP), spot(f, 5, TOP), color=OUT, width=1.2, dash="dashed")
    f.curve(lambda e: at(PAIR, e), -10, 4.05, color=IN, width=1.4)
    f.curve(bent_line, -10, 5, color=GREY, width=0.9)
    dots(c, f, points("DABCO"), r=0.1)
    words(c, 12.35, spot(f, 0, TOP)[1] + 0.32, r"limit of the liquid, $k_\mathrm{dif}$", OUT, "left")
    p = spot(f, -1.2, at(PAIR, -1.2))
    words(c, p[0] - 0.25, p[1] + 0.1, "the equation of Mayr", IN, "left")
    p = spot(f, -0.03, 9.67)
    words(c, p[0], p[1] - 0.45, "measured", "ink")
    words(c, 12.35, spot(f, 0, 8.1)[1], "thin curve: both waiting times together", GREY, "left")
