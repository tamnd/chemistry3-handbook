"""E1, Chapter 10, fig:glu-problem-broken-cup. Three cups that lost their handles again."""

from _e1_10 import arc, area, page, smooth, words

from chb.figlib import FULL, MAIN, figure

DARK, CHINA = "#7C2D12", "#F1F5F9"
TOOTH = (0.05, 0.18, 0.06, 0.2, 0.08, 0.17, 0.05)


@figure("e1-10-problem-broken-cup", size=(FULL, 2.1), kind="drawing",
        alt="Three cups, each with its handle lying free at the right. The handle has two feet. A: the two places on the cup are bare, and both feet of the handle have a smooth dark layer. B: the places on the "
            "cup and the feet of the handle all have dark glue with a rough edge. C: two dark layers and short stumps of the handle are on the cup, and the feet of the handle have rough bare ends.")
def cups(c):
    page(c, FULL, 2.1)
    for k, name in enumerate("ABC"):
        x, y = 0.2 + 4.5 * k, 1.2
        c.rounded_rect(x, y, x + 1.75, y + 2.6, 0.16, color="ink", width=1.1, fill=CHINA)
        c.path(arc((x + 0.875, y + 2.6), 0.86, 0.13), closed=True, color="ink", width=1.0, fill="white")
        e = x + 1.75
        gap = 0.85
        h = e + gap                                            # the feet of the free handle start here
        feet = (y + 0.65, y + 1.95)
        for s in feet:
            if name == "A":
                c.path([(e, s - 0.2), (e, s + 0.2)], color="muted", width=0.9)
                slab(c, h, h + 0.13, s)
            elif name == "B":
                rough(c, e, s, 1, DARK, DARK)
                rough(c, h + 0.13, s, -1, DARK, DARK)
            else:
                slab(c, e, e + 0.13, s)
                rough(c, e + 0.13, s, 1, CHINA, "ink")
        a = h + 0.13
        low, up = feet
        outer = [(a, up + 0.2), (a + 0.55, up + 0.2), (a + 0.95, up - 0.1), (a + 1.05, (low + up) / 2), (a + 0.95, low + 0.1), (a + 0.55, low - 0.2), (a, low - 0.2)]
        inner = [(a, low + 0.2), (a + 0.4, low + 0.2), (a + 0.62, low + 0.4), (a + 0.68, (low + up) / 2), (a + 0.62, up - 0.4), (a + 0.4, up - 0.2), (a, up - 0.2)]
        if name == "C":
            def edge(s, down):
                pts = [(a + 0.05 - t, s - 0.2 + 0.4 * i / 6) for i, t in enumerate(TOOTH)]
                return pts[::-1] if down else pts
            outer = outer[1:-1]
            inner = inner[1:-1]
            area(c, [*edge(up, False), *smooth(outer), *edge(low, False), *smooth(inner)], CHINA, "ink", 1.1, MAIN)
        else:
            area(c, smooth(outer) + smooth(inner), CHINA, "ink", 1.1, MAIN)
        words(c, x + 0.9, 0.7, name)


def slab(c, x0, x1, s):
    area(c, [(x0, s - 0.2), (x1, s - 0.2), (x1, s + 0.2), (x0, s + 0.2)], DARK, DARK, 0.6, MAIN)


def rough(c, x, s, way, fill, colour):
    """A layer on the line x with a rough free edge."""
    pts = [(x + way * t, s - 0.2 + 0.4 * i / 6) for i, t in enumerate(TOOTH)]
    area(c, [(x, s - 0.2), *pts, (x, s + 0.2)], fill, colour, 0.8, MAIN)
