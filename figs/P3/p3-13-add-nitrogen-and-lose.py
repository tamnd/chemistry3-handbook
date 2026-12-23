"""P3, Chapter 13, fig:sqz-add-nitrogen-and-lose. Ammonia from three moles of hydrogen with more and more nitrogen."""

from _p3_13 import AMMO, ATM, GREY, HOT, LEAF, ROSE, dot, page, ph, settle, words

from chb.figlib import FULL, figure

COLOURS = "real"
def made(n):
    return 2 * settle(n, 3, 0, 0, HOT, 100 * ATM)


NS = [0.05 + 11.95 * k / 160 for k in range(161)]
TOP = max(NS + [3.0], key=made)
assert abs(TOP - 3) < 0.05 and round(made(1), 3) == 0.557


@figure("p3-13-add-nitrogen-and-lose", size=(FULL, 3.2), kind="graph",
        alt="The amount of ammonia at balance from three moles of hydrogen at 450 degrees Celsius and 100 atmospheres against "
            "the moles of nitrogen in the feed, from zero to 12. The curve climbs fast, has its top at three moles of "
            "nitrogen and falls slowly after it.")
def add_nitrogen_and_lose(c):
    page(c, FULL, 3.2)
    f = ph.Frame(c, (0, 12), (0, 0.8), box=(1.6, 1.05, 10.4, 7.1))
    f.axes("n(\\mathrm{N_2})", "n(\\mathrm{NH_3})", "mol", "mol", xticks=(0, 2, 4, 6, 8, 10, 12), yticks=(0, 0.2, 0.4, 0.6, 0.8))
    f.curve(([0] + NS, [0] + [made(n) for n in NS]), color=AMMO, width=2.0)
    c.segment(f(3, 0), f(3, made(3)), color="muted", width=0.8, dash="dashed")
    dot(c, f(3, made(3)), AMMO, r=0.11)
    words(c, f(3, made(3)), "the most: 3 mol", pos="above", color=AMMO, gap=5)
    dot(c, f(1, made(1)), GREY, r=0.09)
    words(c, f(1.15, made(1) - 0.02), "1 to 3", pos="right", color=GREY, gap=3)
    words(c, f(2.8, 0.2), "helps", pos="left", color=LEAF, gap=3)
    words(c, f(3.2, 0.2), "harms: it thins the others out", pos="right", color=ROSE, gap=3)
