"""F7, Chapter 12, fig:brk-two-places. A pair of equal levels with one, two, three and four electrons."""

from _f7_12 import DARK, GREY, TURN, WRONG, page, square

from chb.figlib import FULL, boxes, figure

CASES = ((1, ("u", ""), ("", "u")), (2, ("u", "u")), (3, ("ud", "u"), ("u", "ud")), (4, ("ud", "ud")))


@figure("f7-12-one-electron-two-places", size=(FULL, 2.2), kind="drawing",
        alt="Four fields. With one electron: it stands in the first level or in the second one. With two single electrons: one in each level. With three electrons: the pair is in the first level or in the second one. With four electrons: two in each level. Under the first and the third field stands: a choice. Under the second and the fourth: filled alike.")
def places(c):
    page(c, FULL, 2.2)
    x = 0.15
    for n, *ways in CASES:
        w = 4.1 if len(ways) == 2 else 2.2
        choice = len(ways) == 2
        square(c, (x, 1.25), (x + w, 4.35), color=None, fill="#FFF1F2" if choice else "#F1F5F9")
        for k, way in enumerate(ways):
            a = x + 0.25 + 2.05 * k + (0.03 if not choice else 0)
            for j, e in enumerate(way):
                c.segment((a + 0.85 * j, 2.7), (a + 0.85 * j + 0.72, 2.7), color=DARK, width=2.2)
                if e:
                    boxes.spin(c, a + 0.85 * j + 0.36, 2.7, e, height=0.95, color=TURN)
        if choice:
            c.text((x + w / 2, 3.55), "or", size="small", color="mutedtext")
        c.text((x + w / 2, 4.75), ("one electron", "two", "three", "four")[n - 1], size="small", tick=True)
        c.text((x + w / 2, 0.75), "a choice" if choice else "filled alike", size="small", color=WRONG if choice else "mutedtext", tick=True)
        x += w + 0.17
    assert GREY
