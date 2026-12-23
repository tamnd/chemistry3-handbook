"""O1, Chapter 12, fig:rad-lab-results. Two invented results of the home lab: softer bands and stiffer bands."""

from _o1_12 import CENTRE, IN, WARM, page, tint, words

from chb.figlib import FULL, figure

H = 2.9
PLACES = (("sun", WARM), ("under paper", CENTRE), ("drawer", IN), ("jar", "#64748B"))
# invented: smallest, middle and largest length in mm of four bands with the load, after 0, 4 and 8 weeks
SOFTER = {"sun": ((118, 121, 125), (124, 130, 137), (134, 143, 155)), "under paper": ((117, 121, 124), (118, 122, 126), (119, 124, 128)),
          "drawer": ((118, 122, 125), (118, 121, 125), (119, 122, 126)), "jar": ((117, 120, 124), (118, 121, 124), (118, 122, 125))}
STIFFER = {"sun": ((118, 121, 125), (111, 116, 120), (98, 105, 112)), "under paper": ((117, 121, 124), (117, 120, 124), (115, 119, 123)),
           "drawer": ((118, 122, 125), (117, 121, 125), (117, 121, 124)), "jar": ((117, 120, 124), (117, 121, 124), (117, 120, 123))}


@figure("o1-12-lab-two-possible-results", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two invented graphs of the length of a loaded band in millimetres at the start, after four weeks and after eight weeks. In A the bars "
            "of the sun go up from 121 to 143. In B they go down from 121 to 105. The bars of the paper, the drawer and the jar stay near 121 "
            "in both, and they lie on top of each other.")
def two_results(c):
    page(c, FULL, H)
    k, base = 0.066, 1.45

    def up(v):
        return base + k * (v - 95)

    for x0, letter, name, data in ((1.2, "A", "softer in the sun", SOFTER), (7.75, "B", "stiffer in the sun", STIFFER)):
        for v in (100, 120, 140):
            c.segment((x0, up(v)), (x0 + 5.3, up(v)), color="#D3D8DF", width=0.6)
            words(c, x0 - 0.12, up(v), "$%d$" % v, "mutedtext", pos="left")
        c.segment((x0, base), (x0 + 5.3, base), color="ink", width=0.8)
        for w, week in enumerate(("start", "4 weeks", "8 weeks")):
            x = x0 + 0.95 + 1.75 * w
            words(c, x, base - 0.3, week)
            for i, (place, colour) in enumerate(PLACES):
                low, mid, high = data[place][w]
                u = x + 0.36 * (i - 1.5)
                c.polygon([(u - 0.13, up(low)), (u + 0.13, up(low)), (u + 0.13, up(high)), (u - 0.13, up(high))], fill=tint(colour, 0.45), color=colour, width=0.8)
                c.segment((u - 0.13, up(mid)), (u + 0.13, up(mid)), color="ink", width=1.3)
        words(c, x0, 6.35, letter, "accent", pos="right")
        words(c, x0 + 0.45, 6.35, name, pos="right")
    words(c, 0.2, 6.98, "length with the load in mm: invented numbers", "mutedtext", pos="right")
    x = 1.2
    for (place, colour), dx in zip(PLACES, (2.0, 3.2, 2.4, 0)):
        c.polygon([(x, 0.32), (x + 0.26, 0.32), (x + 0.26, 0.58), (x, 0.58)], fill=tint(colour, 0.45), color=colour, width=0.8)
        words(c, x + 0.4, 0.45, place, pos="right")
        x += dx
