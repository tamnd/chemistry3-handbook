"""O3, Chapter 10, fig:may-styrene. The line of styrene with three points and their half-lives."""

from _o3_10 import OUT, clock, dots, lgk, page, plot, spot, time, words

from chb.figlib import FULL, figure

H = 2.8
THREE = ((3.63, "at once"), (0.0, "soon"), (-5.53, "tomorrow"))


@figure("o3-10-styrene-with-three-cations", size=(FULL, H), kind="graph",
        alt="The line of styrene against E with three points: at E = 3.63 lg k is 4.19 and the half-life 45 microseconds; at 0 it is 0.74 and 0.13 s; at -5.53 it is -4.51 and "
            "6.3 hours.")
def styrene(c):
    page(c, FULL, H)
    f = plot(c, (1.2, 1.25, 9.6, 6.0), (-7, 5), (-8, 6), range(-6, 5, 2), range(-8, 7, 2))
    f.curve(lambda e: lgk("styrene", e), -7, 5, color=OUT, width=1.5)
    dots(c, f, [(e, lgk("styrene", e)) for e, _ in THREE], r=0.11)
    for e, t in THREE:
        lg = lgk("styrene", e)
        p = spot(f, e, lg)
        x = p[0] + 0.25
        words(c, x, p[1] - 0.2, f"$\\lg k = {lg:.2f}$", pos="right")
        words(c, x, p[1] - 0.65, f"half after {clock(time(lg))}: {t}", OUT, "right")
