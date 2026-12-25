"""M1, Chapter 10: three views of a living end."""

from _m1_10 import BACK, RADICAL, coil, end_of_chain, page, panel, scheme, tint, walk, words

from chb.figlib import FULL, figure


H = 2.5


@figure("m1-10-three-views-of-a-living-end", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Left: a closed vessel with a red liquid. Middle: six chains of blue beads, each with a bright red end. Right: the last unit of polystyrene, a "
            "carbon atom beside a benzene ring with a lone pair and a minus charge.")
def three_views(c):
    page(c, FULL, H)
    for x, what in ((2.1, "what one sees"), (6.7, "the crowd"), (11.3, "the last unit")):
        words(c, x, 5.85, what)
    c.rounded_rect(1.0, 1.2, 3.2, 3.6, 0.4, fill=tint(RADICAL, 0.62), color=None, layer=BACK)
    c.polygon([(1.0, 3.1), (3.2, 3.1), (3.2, 3.62), (1.0, 3.62)], fill=tint(RADICAL, 0.62), color=None, layer=BACK)
    c.segment((1.0, 3.62), (3.2, 3.62), color=RADICAL, width=1.2)
    c.rounded_rect(1.0, 1.2, 3.2, 4.9, 0.4, color="ink", width=1.3)
    c.segment((1.35, 4.9), (2.85, 4.9), color="ink", width=3.2)
    panel(c, 4.5, 1.0, 8.9, 5.2)
    for j, (x, y, a) in enumerate(((4.9, 1.5, 20), (4.9, 2.4, -10), (4.95, 3.5, 25), (6.6, 4.8, -40), (8.4, 1.4, 120), (6.2, 1.4, 20))):
        coil(c, walk(9 if j not in (3, 5) else 7, (x, y), step=0.27, turn=45, seed=21 + j, toward=a), "pair")
    e, _ = scheme(c, end_of_chain(charge="-"), 1, 9.9, 3.2, bond=0.92, rest=(1,), glow=(3,), pairs=(3,))
    words(c, (e.box[0] + e.box[2]) / 2, 0.75, "a pair and a minus charge", "mutedtext")
