"""O1, Chapter 12, fig:rad-story-1933. Allyl bromide and hydrogen bromide: without air, with air, with air and an antioxidant."""

from _o1_12 import BR, IN, page, tint, words

from chb.figlib import FULL, figure

H = 2.6
AIR = [(-0.18, 2.2), (0.15, 2.0), (-0.05, 1.72), (0.2, 1.55), (-0.22, 1.42)]


@figure("o1-12-story-1933", size=(FULL, H), aspect="auto", kind="story",
        alt="Three closed glass tubes with one liquid. Without air: 65 to 85 percent of the 1,2-dibromide after about ten days. With air: about 87 "
            "percent of the 1,3-dibromide, in one case after an hour. With air and an antioxidant: slow again, and most of it is the 1,2-dibromide.")
def story_1933(c):
    page(c, FULL, H)
    for x, title, air, stop, time in ((2.3, "without air", False, False, "about ten days"), (6.75, "with air", True, False, "in one case an hour"),
                                      (11.2, "with air and an antioxidant", True, True, "slow again")):
        words(c, x, 6.2, title)
        y = 2.95
        c.rounded_rect(x - 0.36, y + 0.02, x + 0.36, y + 1.1, 0.3, fill="#DCE9F5", color=None)
        c.rounded_rect(x - 0.38, y, x + 0.38, y + 2.7, 0.34, color="ink", width=1.1)
        if air:
            for dx, dy in AIR:
                c.circle((x + dx, y + dy), 0.07, fill="#C2410C", color=None)
        if stop:
            for dx, dy in ((-0.15, 0.4), (0.14, 0.62), (0.0, 0.85)):
                c.polygon([(x + dx - 0.08, y + dy - 0.08), (x + dx + 0.08, y + dy - 0.08), (x + dx + 0.08, y + dy + 0.08), (x + dx - 0.08, y + dy + 0.08)],
                          fill="#15803D", color=None)
        words(c, x, 2.45, time, "mutedtext")
        a, w = x - 1.95, 0.039
        bar = lambda p, q, colour, k: c.polygon([(a + w * p, 1.35), (a + w * q, 1.35), (a + w * q, 2.0), (a + w * p, 2.0)], fill=tint(colour, k), color="ink", width=0.7)
        if not air:
            bar(0, 65, IN, 0.6)
            bar(65, 85, IN, 0.85)
            bar(85, 100, BR, 0.6)
            words(c, a + w * 32, 1.67, "65 to 85")
        elif not stop:
            bar(0, 13, IN, 0.6)
            bar(13, 100, BR, 0.6)
            words(c, a + w * 56, 1.67, "about 87")
        else:
            c.polygon([(a, 1.35), (a + w * 100, 1.35), (a + w * 100, 2.0), (a, 2.0)], fill=tint(IN, 0.85), color="ink", width=0.7, dash="dashed")
            words(c, x, 1.67, "most of it 1,2")
    for x, colour, t in ((1.3, IN, "\\% of 1,2-dibromopropane"), (7.4, BR, "\\% of 1,3-dibromopropane")):
        c.polygon([(x, 0.3), (x + 0.45, 0.3), (x + 0.45, 0.65), (x, 0.65)], fill=tint(colour, 0.6), color="ink", width=0.7)
        words(c, x + 0.6, 0.48, t, pos="right")
