"""F2, Chapter 9, fig:tlc-spot-by-capillary. A small spot from a thin glass tube, and a drop that was too large."""

from _f2_09_plate import LIQUID, page, plate, shadow, tint

from chb.figlib import WIDE, figure


@figure("f2-09-spot-by-capillary", size=(WIDE, 2.8), kind="apparatus",
        alt="Two pairs of plates. In (a) a thin glass tube has made a small spot, and after the run there are two round spots. In (b) a large drop covers half of the lane, and after the run the two spots have grown into each other. A cross stands on (b).")
def spot_by_capillary(c):
    page(c, WIDE, 2.8)
    k = 0.062
    for i, (r, letter, words) in enumerate(((1.4, "(a)", "a small spot"), (6.4, "(b)", "a drop, too large"))):
        x = 0.5 + 5.5 * i
        p = plate(c, (x, 1.0), k, w=30, front=None, lamp=True, spots=[(15, 0, 1.0, r)])
        q = plate(c, (x + 2.5, 1.0), k, w=30, lamp=True)
        for y in (17, 28):
            shadow(c, q(15, y), k * (1.7 * r if i == 0 else 1.25 * r), 1.0 if i == 0 else 0.8)
        if i:
            for s in (1, -1):
                c.segment((x + 0.1, 3.3 - 2.1 * s), (x + 4.26, 3.3 + 2.1 * s), color="accent", width=2.2)
        tip = p(15.6, 1.2)
        if i == 0:
            for d in (0, 0.09):
                c.segment((tip[0] + d, tip[1]), (tip[0] + d + 0.55, tip[1] + 2.6), width=0.7)
            c.path([(tip[0], tip[1]), (tip[0] + 0.09, tip[1]), (tip[0] + 0.09 + 0.11, tip[1] + 0.52), (tip[0] + 0.11, tip[1] + 0.52)], closed=True, fill=tint(LIQUID, 0.35), color=None)
        c.text((x + 0.93, 0.68), "before", gap=0, size="footnotesize", color="mutedtext")
        c.text((x + 3.43, 0.68), "after", gap=0, size="footnotesize", color="mutedtext")
        c.text((x + 2.18, 0.22), f"{letter} {words}", gap=0)
    c.text((0.5, 6.5), "glass tube, thin as a hair", pos="right", gap=0, size="footnotesize")
    c.segment((1.7, 6.3), (2.02, 4.2), color="muted", width=0.6)
