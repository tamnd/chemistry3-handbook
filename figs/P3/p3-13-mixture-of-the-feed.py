"""P3, Chapter 13, fig:sqz-mixture-of-the-feed. The share of ammonia against the ratio in the feed."""

from _p3_13 import AMMO, ATM, HOT, dot, page, ph, share, words

from chb.figlib import FULL, figure

COLOURS = "real"
def got(h):
    return 100 * share(HOT, 100 * ATM, start=(1, h, 0, 0))


HS = [0.5 + 7.5 * k / 150 for k in range(151)]
assert abs(max(HS, key=got) - 3) < 0.06 and round(got(2), 1) == 15.5 and round(got(4), 1) == 15.8


@figure("p3-13-mixture-of-the-feed", size=(FULL, 3.0), kind="graph",
        alt="The share of ammonia at 450 degrees Celsius and 100 atmospheres against the moles of hydrogen for one mole of "
            "nitrogen in the feed, from one half to 8. The curve has a flat top at 3 with 16.2 percent. At 2 it is 15.5, at 4 "
            "it is 15.8.")
def mixture_of_the_feed(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (0, 8), (0, 20), box=(1.6, 1.05, 10.2, 6.7))
    f.axes("n(\\mathrm{H_2})/n(\\mathrm{N_2})", "\\text{ammonia}", "", "percent", xticks=range(9), yticks=(0, 5, 10, 15, 20))
    f.curve((HS, [got(h) for h in HS]), color=AMMO, width=2.0)
    for h, pos in ((2, "above left"), (3, "above"), (4, "above right")):
        c.segment(f(h, 0), f(h, got(h)), color="muted", width=0.7, dash="dashed")
        dot(c, f(h, got(h)), AMMO)
        words(c, f(h, got(h)), f"{got(h):.1f}", pos=pos, color=AMMO, gap=5)
