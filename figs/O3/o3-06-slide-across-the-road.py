"""O3, Chapter 6: slide across the road."""

from _o3_06 import GREY, OUT, Land, np, page, the_map, the_ring, words

from chb.figlib import FULL, figure


@figure("o3-06-slide-across-the-road", size=(FULL, 2.75), aspect="auto", kind="phase-map",
        alt="Two maps. Left: a ring near the middle. Right: the corner of the cation is 60 kilojoule per mole lower, and the ring has moved toward this corner. An open grey "
            "ring shows the old place, and an arrow goes from it to the new one.")
def slide_across_the_road(c):
    page(c, FULL, 2.75)
    old = Land().top()
    for x0, land, name in ((0.95, Land(), "before"), (7.75, Land(cation=90), "the cation is better")):
        at = the_map(c, x0, 0.95, 5.05, land)
        words(c, x0 + 2.3, 6.35, name, OUT if land.up < 150 else "ink")
        if land.up < 150:
            the_ring(c, at(*old), GREY)
            p, q = np.array(at(*old)), np.array(at(*land.top()))
            u = (q - p) / np.hypot(*(q - p))
            c.arrow(p + 0.2 * u, q - 0.2 * u, color=OUT, width=1.6)
