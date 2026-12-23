"""P3, Chapter 6, fig:gib-misconception-g-is-heat. The heat and the Gibbs energy of two bags as arrows up and down."""

from _p3_06 import BAG, COLD, FREE, GREY, HEAT, RUST, STOCK, bag, gibbs, page, say

from chb.figlib import FULL, figure

H = 2.75
assert round(gibbs(*BAG), 1) == -6.7 and round(gibbs(*RUST), 1) == -371.1


@figure("p3-06-misconception-g-is-heat", size=(FULL, H), kind="drawing",
        alt="Two bags. The cold bag: delta H is plus 25.7 kilojoules, an arrow up, and delta G is minus 6.7, an arrow down. The warm bag: delta H is minus 412.1 kilojoules, an arrow down, and delta G is minus 371.1, "
            "an arrow down. The lengths of the arrows are not to scale.")
def two_bags(c):
    page(c, FULL, H)
    mid = 2.75
    for x, name, col, h, g in ((1.35, "cold", COLD, BAG[0], gibbs(*BAG)), (8.2, "warm", HEAT, RUST[0], gibbs(*RUST))):
        bag(c, x, mid, 1.9, 2.3, col, name)
        c.segment((x + 1.3, mid), (x + 4.9, mid), color=STOCK, width=0.9)
        for dx, v, sym, colour in ((2.1, h, r"\Delta H", HEAT), (4.0, g, r"\Delta G", FREE)):
            s = 1 if v > 0 else -1
            c.arrow((x + dx, mid), (x + dx, mid + s * 1.5), color=colour, width=3.2)
            say(c, x + dx, mid + s * 2.0, f"${v:+.1f}$ kJ", colour)
            say(c, x + dx, mid - s * 0.4, f"${sym}$", colour)
    c.segment((6.75, 0.5), (6.75, 5.6), color=GREY, width=0.5)
    say(c, 6.7, 6.4, r"$\Delta H$ up or down, $\Delta G$ down in both", "mutedtext")
