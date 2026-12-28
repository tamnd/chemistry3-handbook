from _p8 import EDGE, GLASS, GREY, STRUT, TAIL, WATER, page, smooth, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-glass-of-sparkling-water", size=(FULL, 3.4), kind="drawing",
        alt="A glass of water. Strings of bubbles rise from four places at the wall and the bottom, and the bubbles get larger on the "
            "way up. A circle enlarges one place: a fibre on the glass holds a pocket of gas, and a bubble leaves its end.")
def glass(c):
    page(c, FULL, 3.4)
    wall = lambda y: 1.55 + 0.09 * (y - 0.9)  # noqa: E731
    x0 = 3.0
    c.path([(x0 - wall(1.1), 1.1), (x0 + wall(1.1), 1.1), (x0 + wall(7.2), 7.2), (x0 - wall(7.2), 7.2)], closed=True, color=None, fill=tint(WATER, 0.78), layer=BACK)
    c.segment((x0 - wall(7.2), 7.2), (x0 + wall(7.2), 7.2), color=EDGE, width=1.2)
    c.path([(x0 - wall(8.2), 8.2), (x0 - wall(0.9), 0.9), (x0 + wall(0.9), 0.9), (x0 + wall(8.2), 8.2)], color=GLASS, width=3.0)
    for x, y, step in ((2.1, 1.2, 0.62), (3.35, 1.2, 0.5), (4.52, 3.0, 0.55), (1.28, 4.4, 0.6)):
        r, q = 0.05, y + 0.1
        while q < 7.05:
            c.circle((x, q), r, color=EDGE, width=0.8, fill="white", layer=MARK)
            q += step
            r += 0.018
    c.circle((4.6, 3.0), 0.32, color=GREY, width=0.9, layer=MARK)
    # the place, enlarged
    mx, my, big = 9.2, 4.6, 2.35
    c.segment((4.72, 3.3), (7.6, 6.35), color="muted", width=0.5)
    c.segment((4.72, 2.7), (7.7, 2.8), color="muted", width=0.5)
    c.circle((mx, my), big, color=GREY, width=1.2, fill=tint(WATER, 0.78), layer=FILL)
    c.path([(mx + 1.75, my - 1.57), (mx + 1.75, my + 1.57)], color=GLASS, width=7.0, layer=MARK)
    fibre = [(mx + 1.6, my - 0.9), (mx + 0.9, my - 0.55), (mx + 0.1, my - 0.5), (mx - 0.7, my - 0.1)]
    c.path(smooth(fibre), color=TAIL, width=9.0, layer=MARK)
    c.path(smooth(fibre)[8:], color="white", width=4.5, layer=MARK + 1)
    c.circle((mx - 0.95, my + 0.12), 0.3, color=EDGE, width=1.0, fill="white", layer=MARK + 1)
    c.circle((mx - 1.0, my + 1.25), 0.36, color=EDGE, width=1.0, fill="white", layer=MARK)
    c.text((mx + 0.35, my + 0.45), "gas in a fibre")
    c.text((mx, my - 1.6), "water")
    c.text((mx, 1.5), STRUT + "enlarged, not to scale", color=GREY)
    c.text((x0, 0.4), STRUT + "each string has its place")
