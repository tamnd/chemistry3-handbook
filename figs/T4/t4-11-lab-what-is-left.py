"""T4, Chapter 11, fig:btx-lab-what-is-left. Colour card from 0 to 5, and two invented rows of results."""

from _t4_11 import FULL, GREY, f, figure, page, rect, tint, words

H = 2.75
BLUE = "#1E6FD0"
FREE = [5 * 0.4**n for n in range(6)]
HELD = [2.5 + 2.5 * 0.4**n for n in range(6)]


def ink(v):
    return "#ffffff" if v < 0.06 else tint(BLUE, 1 - 0.19 * v)


@figure("t4-11-lab-what-is-left", size=(FULL, H), kind="drawing",
        alt="Above, a card of six fields from white, number 0, to full blue, number 5. Below, two rows of six squares after 0 to 5 rinsings. In the first row the blue is gone after four rinsings. In the second row it stops at a middle blue.")
def draw(c):
    page(c, FULL, H)
    words(c, 0.3, 6.2, "colour card", pos="right", gap=0)
    for k in range(6):
        x = 5.0 + 1.45 * k
        rect(c, x - 0.62, 5.8, x + 0.62, 6.6, "ink", 0.9, ink(k))
        words(c, x, 5.45, str(k))
    c.segment((0.3, 4.95), (13.2, 4.95), color=GREY, width=0.7)
    words(c, 0.3, 4.5, "rinsings", pos="right", colour="mutedtext", gap=0)
    for row, (name, y) in zip((FREE, HELD), ((["nothing holds it", "(invented)"], 3.2), (["a part is held", "(invented)"], 1.4)), strict=True):
        words(c, 1.8, y, name)
        for k, v in enumerate(row):
            x = 5.0 + 1.45 * k
            rect(c, x - 0.45, y - 0.45, x + 0.45, y + 0.45, "ink", 0.9, ink(v))
            words(c, x, y - 0.75, f"{v:.0f}", colour="mutedtext")
            if y > 3:
                words(c, x, 4.5, str(k), colour="mutedtext")
