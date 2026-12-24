"""F6, Chapter 4, fig:phg-open-or-closed. One closed glass at three moments and the two foretellings. The still picture of the moving figure phg-open-or-closed."""

from _f6_04 import FIRE, FULL, GREY, INK, METAL, SOURCE, W, box, figure, glass, page, say, tint, weight


@figure("f6-04-open-or-closed-vessel", size=(FULL, 3.45), aspect="auto", kind="drawing",
        alt="Three columns: before the fire, after the fire and still closed, after opening. In each a round glass with tin hangs "
            "on a balance. Upper row, if fire comes in through the glass: at rest, heavier, heavier. Lower row, if the tin takes a "
            "part of the air: at rest, at rest, heavier, and an arrow shows air that goes in through the neck.")
def open_or_closed_vessel(c):
    page(c, FULL, 3.45)
    heads = ("before the fire", "after the fire, still closed", "opened")
    for k, words in enumerate(heads):
        say(c, 4.35 + 3.6 * k, 8.4, rf"\textbf{{{words}}}")
    for y, lines, colour, states in ((4.5, ["If fire comes", "in through", "the glass"], FIRE, (0, 1, 1)), (0.35, ["If the tin", "takes a part", "of the air"], SOURCE, (0, 0, 1))):
        box(c, 0.1, y, W - 0.1, y + 3.55, tint(colour, 0.95), None)
        say(c, 0.3, y + 2.35, lines, pos="right", color=colour, lead=0.48)
        for k, down in enumerate(states):
            x, tip = 4.35 + 3.6 * k, 0.3 * down
            c.segment((x, y + 0.15), (x, y + 3.2), color=METAL, width=2.2)
            c.segment((x - 0.5, y + 0.15), (x + 0.5, y + 0.15), color=METAL, width=2.4)
            c.segment((x - 0.95, y + 3.2 - tip), (x + 0.95, y + 3.2 + tip), color=INK, width=1.8)
            c.circle((x, y + 3.2), 0.07, n=20, color=INK, fill="white", width=0.9)
            top = y + 3.2 - tip
            c.segment((x - 0.95, top), (x - 0.95, top - (0.71 if k == 2 else 0.45)), color=GREY, width=0.8)
            glass(c, x - 0.95, top - 1.83, 0.64, "open" if k == 2 else "sealed", skin=k > 0)
            weight_y = y + 1.35 + tip
            c.segment((x + 0.95, y + 3.2 + tip), (x + 0.95, weight_y + 0.45), color=GREY, width=0.8)
            weight(c, x + 0.95, weight_y, 0.55)
            if k == 2 and colour == SOURCE:
                c.path([(x - 0.2, top - 0.35), (x - 0.75, top - 0.4), (x - 0.92, top - 1.0)], color=colour, width=1.3, arrow="->", smooth=True)
            say(c, x + 0.42, y + 0.55, "heavier" if down else "at rest", pos="right", color=colour if down else GREY)
