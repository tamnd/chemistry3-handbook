"""O3, Chapter 10, fig:may-wrong-good. A partner with the badge "good", crossed out, and the same partner with its two addresses."""

from _o3_10 import GREY, IN, OUT, PURPLE, clock, cross, hook, ion, lgk, number_box, page, time, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o3-10-misconception-good-nucleophile", size=(FULL, H), kind="drawing",
        alt="Above, crossed out: a chloride ion with the badge good nucleophile. Below, with a hook: a chloride ion with two questions and their answers, for whom, the cation with "
            "E = -4.72, and in which liquid, 80 percent ethanol, and the half-life that follows.")
def badge(c):
    page(c, FULL, H)
    for y in (4.95, 1.65):
        ion(c, 2.1, y, r"$\mathrm{Cl^-}$", PURPLE, 0.5)
    c.segment((0.3, 3.55), (13.1, 3.55), color=GREY, width=0.6, dash="dashed")
    cross(c, 0.8, 4.95, 0.22)
    hook(c, 0.8, 1.65, 0.24)
    number_box(c, 5.2, 4.95, 4.2, 0.8, "a good nucleophile", GREY)
    words(c, 7.6, 4.95, "Good for whom, and where?", GREY, "right")
    for x, t, v, ink in ((4.6, "for whom?", "the cation", OUT), (7.85, "in which liquid?", r"80\,\% ethanol", IN)):
        number_box(c, x, 1.65, 3.05, 1.35, [t, v], ink)
    c.arrow((9.5, 1.65), (10.0, 1.65), color=GREY, width=1.1)
    words(c, 4.6, 0.55, "$E = -4.72$", OUT)
    words(c, 7.85, 0.55, r"$N = 13.00$, $s_\mathrm{N} = 0.60$", IN)
    number_box(c, 11.65, 1.65, 3.1, 1.35, ["half-life with 1 mol/L:", clock(time(lgk("chloride", -4.72)))], PURPLE)
