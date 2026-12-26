"""P6, Chapter 5, fig:stp-step-too-high. The first steps of three motions of CO beside a visitor who is kT high."""

from _p6_05 import CO, ENERGY, FULL, GREY, MANY, ROOM, SMALL, STORE, THETA_V, WAY, page, rect, tint, words

from chb.figlib import figure


def visitor(c, x, y, h):
    """A visitor of the height h on the floor at (x, y)."""
    c.path([(x - 0.2 * h, y + 0.03), (x - 0.2 * h, y + 0.5 * h), (x - 0.12 * h, y + 0.62 * h), (x + 0.12 * h, y + 0.62 * h),
            (x + 0.2 * h, y + 0.5 * h), (x + 0.2 * h, y + 0.03)], closed=True, width=0.9, color=STORE, fill=tint(STORE, 0.5))
    c.circle((x, y + 0.8 * h), 0.18 * h, width=0.9, color=STORE, fill=tint(STORE, 0.5))


@figure("p6-05-step-too-high", size=(FULL, 3.4), kind="drawing",
        alt="Three stairs, each with the same small visitor whose height is kT at 25 degrees Celsius. The stair of the flying "
            "has no height that you can see, that of the turning is a thin line, 0.019 kT, and that of the shaking is a wall "
            "10.3 times as high as the visitor.")
def f(c):
    page(c, FULL, 3.4)
    unit, y0 = 0.62, 1.55
    turn, shake = 2 * CO / ROOM, THETA_V["CO"] / ROOM
    assert round(turn, 3) == 0.019 and round(shake, 1) == 10.3
    for x, name, s, step, color in ((0.4, "flying", r"$10^{-17}\,kT$", 0.0, WAY), (4.8, "turning", r"$0.019\,kT$", turn, MANY),
                                    (9.2, "shaking", r"$10.3\,kT$", shake, ENERGY)):
        top = y0 + unit * step
        rect(c, x + 2.0, y0 - 0.25, x + 3.9, top, color=None, fill=color, k=0.72, width=0.0)
        rect(c, x, y0 - 0.25, x + 2.0, y0, color=None, fill=color, k=0.86, width=0.0)
        c.path([(x, y0), (x + 2.0, y0), (x + 2.0, top), (x + 3.9, top)], width=1.6)
        visitor(c, x + 1.1, y0, unit)
        words(c, x + 1.95, 0.85, name, color=color)
        words(c, x + 1.95, 0.4, s, size=SMALL, color=color)
    c.segment((0.45, y0), (0.45, y0 + unit), color=GREY, width=0.8, arrow="<->")
    words(c, 0.6, y0 + unit / 2 + 0.55, "$kT$", size=SMALL, color=GREY)
    words(c, 12.15, 4.7, "a wall", color=ENERGY)
