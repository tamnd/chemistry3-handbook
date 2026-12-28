"""T2, Chapter 3, fig:cdc-check-slab. Four slabs of one material with the same two temperatures."""

from _t2_03 import COLD, FULL, HEAT, STILL, figure, flux, page, tint, words


def slab(c, x, y, d, w, h):
    """A slab seen from the front and a little from above: thickness d to the right, depth w, height h."""
    s = (0.5 * w, 0.32 * w)
    ink = STILL
    c.polygon([(x, y), (x + d, y), (x + d, y + h), (x, y + h)], fill=tint(ink, 0.75), color=ink, width=0.9)
    c.polygon([(x, y + h), (x + d, y + h), (x + d + s[0], y + h + s[1]), (x + s[0], y + h + s[1])], fill=tint(ink, 0.85), color=ink, width=0.9)
    c.polygon([(x + d, y), (x + d + s[0], y + s[1]), (x + d + s[0], y + h + s[1]), (x + d, y + h)], fill=tint(COLD, 0.65), color=ink, width=0.9)
    c.segment((x, y), (x, y + h), color=HEAT, width=3.0)


@figure("t2-03-check-slab", size=(FULL, 2.35), kind="drawing",
        alt="Four slabs with a hot face on the left and a cold face on the right. Slab B is twice as thick as slab A. Slab C is as thick as A "
            "and has twice the area. Slab D has twice the thickness and twice the area.")
def views(c):
    page(c, FULL, 2.35)
    for x, d, h, name, a, b in ((0.9, 0.7, 1.6, "A", "$d$", "$A$"), (4.0, 1.4, 1.6, "B", "$2d$", "$A$"), (7.7, 0.7, 3.2, "C", "$d$", "$2A$"),
                                (10.8, 1.4, 3.2, "D", "$2d$", "$2A$")):
        slab(c, x, 1.0, d, 1.2, h)
        c.arrow((x, 0.72), (x + d, 0.72), color="ink", width=0.7, both=True)
        words(c, x + d / 2, 0.35, a)
        words(c, x + d + 0.3, 1.0 + h / 2 + 0.2, b)
        words(c, x + d / 2 + 0.3, 1.0 + h + 0.8, name)
        flux(c, (x - 0.7, 1.0 + h / 2), (x - 0.08, 1.0 + h / 2), "heat")
    words(c, 0.2, 5.6, "hot on the left, cold on the right, the same two temperatures for all", pos="right", colour="mutedtext")
