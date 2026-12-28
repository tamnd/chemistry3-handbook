"""T2, Chapter 9, fig:dst-error-tower-does-the-work. The tower with heat and, later, without."""

from _t2_09 import FULL, GREY, OUR, cross, foot, head, hook, page, rect, shade, shell, tower, tray, words

from chb.figlib import figure

SHARES = [x for x, _ in OUR.floors]


@figure("t2-09-error-tower-does-the-work", size=(FULL, 3.5), kind="drawing",
        alt="Two towers. The left one has heat going in at the boiler and out at the condenser, and its floors go from green at the top to ochre at the "
            "bottom. The right one has no heat. Its plates are dry, and all the liquid stands at the bottom in one middle colour.")
def views(c):
    page(c, FULL, 3.5)
    y, w, h = 2.1, 1.3, 4.7
    tower(c, 0.8, y, w, h, 11, colours=SHARES, vapours=False, drop=False, chan=0.15, lip=0.2)
    head(c, 0.8, y, w, h, out=1.5, high=0.55, name="", box=(1.0, 0.45))
    foot(c, 0.8, y, w, out=1.5, name="", box=(1.0, 0.5), up=0.3)
    words(c, 4.35, 5.2, "with heat", pos="center")
    hook(c, 3.2, 5.2)
    x = 7.6
    shell(c, x, y, w, h)
    gap = h / 12
    for i in range(11):
        tray(c, x + 0.03, x + w - 0.03, y + h - gap * (i + 0.8), 0.62 * gap, right=i % 2 == 1, chan=0.15, lip=0.0, fill="#FFFFFF", k=0, drop=False)
    rect(c, x + 0.03, y - 0.02, x + w - 0.03, y + 0.36, fill=shade(0.5), k=0, width=0, colour=shade(0.5))
    c.polygon([(x + 0.05, y), (x + 0.2, y - 0.14), (x + 0.45, y - 0.22), (x + w / 2, y - 0.24), (x + w - 0.45, y - 0.22), (x + w - 0.2, y - 0.14),
               (x + w - 0.05, y)], fill=shade(0.5), color=None, width=0)
    words(c, x + 2.0, 5.2, "some time without heat", pos="right")
    cross(c, x + 1.75, 5.2, r=0.13)
    words(c, x + 2.0, 2.2, "all mixed, half and half", pos="right")
    for i in range(41):
        c.segment((9.6 + 0.07 * i, 0.55), (9.6 + 0.07 * (i + 1), 0.55), color=shade(i / 40), width=7)
    words(c, 9.45, 0.55, "toluene", pos="left", colour=GREY)
    words(c, 9.6, 1.0, "colour of the liquid", pos="right", colour=GREY)
    words(c, 12.6, 0.55, "benzene", pos="right", colour=GREY)
