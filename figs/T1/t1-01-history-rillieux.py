"""T1, Chapter 1. The idea of Norbert Rillieux (refs inventrillieux2026, parishesrillieux2026): the steam of one pan heats the
next. A drawing of the idea, and not of his machine."""

from _t1 import ENERGY, GREY, MASS, SUGAR, arrow, page, tint, words

from chb.figlib import FILL, FULL, MARK, figure

H = 2.75


@figure("t1-01-history-rillieux", size=(FULL, H), kind="story",
        alt="Four closed pans in a row, half full of juice. Steam from outside runs through a bent red pipe in the first pan. The steam that rises from the first pan runs through the pipe in the second, and so on. The steam of the last pan goes to a cold place, where it becomes water. The juice runs from pan to pan and darkens from left to right. Under the pans a wedge gets thinner: the pressure falls, and with it the temperature at which the juice boils.")
def way(c):
    page(c, FULL, H)
    y0, w, h = 2.55, 1.7, 2.6
    xs = [2.45 + 2.75 * k for k in range(4)]
    for k, x in enumerate(xs):
        c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + h - 0.4), (x + 0.25, y0 + h), (x - 0.25, y0 + h),
                (x - w / 2, y0 + h - 0.4)], closed=True, width=1.2)
        c.path([(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y0 + 1.35), (x - w / 2, y0 + 1.35)], closed=True, color=None,
               fill=tint(SUGAR, 0.88 - 0.2 * k), layer=FILL)
        for a, b in ((-0.5, 1.0), (0.1, 1.13), (0.45, 0.95), (-0.15, 0.25), (0.55, 0.2)):
            c.circle((x + a, y0 + b), 0.06, color=GREY, width=0.6, fill="white", layer=MARK)
        # the bent pipe in which the steam gives its heat
        c.path([(x - w / 2 - 0.55, y0 + 0.75), (x + 0.5, y0 + 0.75), (x + 0.5, y0 + 0.45), (x - 0.5, y0 + 0.45)], color=ENERGY,
               width=2.4, arrow="->")
        words(c, x, y0 + 1.75, f"pan {k + 1}")
        # its steam goes over to the next pan
        end = x + w / 2 + 0.5
        if k < 3:
            c.path([(x, y0 + h), (x, y0 + h + 0.55), (end, y0 + h + 0.55), (end, y0 + 0.75)], color=ENERGY, width=1.4)
        else:
            c.path([(x, y0 + h), (x, y0 + h + 0.55), (end + 0.35, y0 + h + 0.55)], color=ENERGY, width=1.4, arrow="->")
        # the juice
        if k < 3:
            arrow(c, [(x + w / 2, y0 + 0.2), (x + w / 2 + 1.05, y0 + 0.2)], width=1.8)
    arrow(c, [(0.1, y0 + 0.2), (xs[0] - w / 2, y0 + 0.2)], width=1.8)
    arrow(c, [(xs[3] + w / 2, y0 + 0.2), (13.35, y0 + 0.2)], width=1.8)
    words(c, 0.05, y0 - 0.2, "juice", pos="right")
    words(c, 13.4, y0 - 0.2, "syrup", pos="left")
    words(c, 0.05, y0 + 1.1, "steam", pos="right", colour=ENERGY)
    words(c, xs[1] - 1.35, y0 + h + 0.85, "steam of pan 1", colour=ENERGY)
    words(c, xs[2] - 1.35, y0 + h + 0.85, "steam of pan 2", colour=ENERGY)
    words(c, 13.4, y0 + h + 0.85, "to a cold place", colour=ENERGY, pos="left")
    c.path([(1.6, 1.75), (1.6, 1.15), (11.55, 1.4), (11.55, 1.5)], closed=True, color=MASS, width=0.8, fill=tint(MASS, 0.6))
    words(c, 1.6, 0.75, "high pressure, boils hot", pos="right")
    words(c, 11.55, 0.75, "low pressure, boils less hot", pos="left")
