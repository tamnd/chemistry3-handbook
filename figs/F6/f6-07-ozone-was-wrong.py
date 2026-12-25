"""F6, Chapter 7, fig:krl-ozone. Ozone as printed in 1858, ozone today, and ordinary oxygen."""

from _f6_07 import GREY, INK, SLIP, SOURCE, TODAY, figure, page, say, wall


@figure("f6-07-ozone-was-wrong", size=(4.77, 1.75), aspect="auto", kind="graph",
        alt="Three bars built from bricks of 16. Ozone as printed in 1858: 128, eight bricks. Ozone today: 48, three bricks. Oxygen, "
            "in 1858 and today: 32, two bricks.")
def ozone_was_wrong(c):
    page(c, 4.77, 1.75)
    for y, name, v, ink in ((3.3, "ozone, 1858", 128, SLIP), (2.2, "ozone, today", 48, TODAY), (1.1, "oxygen, 1858 and today", 32, SOURCE)):
        say(c, 4.05, y, name, pos="left", color=INK if ink == SOURCE else ink)
        end = wall(c, 4.3, y, 0.046, v, 16, "O", h=0.62)
        say(c, end + 0.2, y, str(v), pos="right", color=ink)
        say(c, end + 1.0, y, f"{v // 16} bricks", pos="right", color=GREY)
    c.segment((4.3, 3.85), (4.3, 0.55), color=GREY, width=1.0)
    say(c, 4.3, 4.1, "one molecule, one brick = 16", pos="right", color=GREY)
