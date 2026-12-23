"""A2, Chapter 4, fig:frg-look-here. One bond, one cut, two sides, one charge."""

from _a2_04 import FULL, GREY, ION, LOST, figure, page, plus, tint, words


@figure("a2-04-look-here-first", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="At the left two large rings, A and B, are joined by a bond with a dashed cut through it, and one plus charge stands over "
            "both. Two arrows lead to two rows. In the upper row A has the plus and is seen, and B is grey and not seen. In the lower row B has the plus "
            "and is seen, and A is not seen.")
def look(c):
    page(c, FULL, 2.5)
    c.segment((1.75, 3.2), (3.05, 3.2), color="ink", width=2.4)
    for x, r, t in ((1.05, 0.75, "A"), (3.6, 0.55, "B")):
        c.circle((x, 3.2), r, color="ink", width=1.2, fill="#F1F5F9")
        words(c, x, 3.2, t, size="large")
    c.segment((2.42, 2.3), (2.42, 4.1), color=LOST, width=1.5, dash="densely dashed")
    plus(c, 2.42, 4.75, 0.2)
    words(c, 2.42, 5.3, "one charge for both")
    words(c, 2.42, 1.9, "one cut")
    for y, seen in ((4.6, 0), (1.6, 1)):
        c.arrow((4.6, 3.2 + 0.25 * (1 if y > 3 else -1)), (5.7, y), color=GREY, width=1.2)
        for k, (x, r, t) in enumerate(((6.75, 0.75, "A"), (8.95, 0.55, "B"))):
            ink = ION if k == seen else GREY
            c.circle((x, y), r, color=ink, width=1.8 if k == seen else 1.0, fill=tint(ink, 0.85) if k == seen else "white",
                     dash="solid" if k == seen else "densely dashed")
            words(c, x, y, t, size="large", colour="ink" if k == seen else "mutedtext")
            if k == seen:
                plus(c, x + 0.75 * r, y + 0.75 * r, 0.19, ink)
        words(c, 11.75, y + 0.25, ("A" if seen == 0 else "B") + " gives a peak", colour=ION)
        words(c, 11.75, y - 0.25, ("B" if seen == 0 else "A") + " gives nothing", colour="mutedtext")
    c.segment((6.0, 3.1), (13.2, 3.1), color="light", width=0.6)
    words(c, 9.6, 3.1, "or", colour="mutedtext", halo=True)
