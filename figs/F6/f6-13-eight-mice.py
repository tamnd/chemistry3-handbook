"""F6, Chapter 13, fig:nmt-mice. The night from Saturday 25 May 1940: four mice with the powder, four without."""

from _f6_13 import FULL, GREY, MARK, SLIP, bold, box, dot, figure, mouse, page, say, tint


@figure("f6-13-eight-mice", size=(FULL, 2.7), aspect="auto", kind="story",
        alt="Two rows of four mice on Saturday evening and at 3.45 on Sunday morning. All eight have got the same bacteria. The upper four got the powder and are drawn in full on both sides. The lower four got no powder; on Sunday they "
            "are only dashed outlines.")
def night(c):
    page(c, FULL, 2.7)
    box(c, 0.05, 5.55, 13.4, 6.6, SLIP, tint(SLIP, 0.92), 0.8)
    say(c, 6.73, 6.07, "Saturday, 25 May 1940: all eight mice get the same bacteria", size="small")
    for r, (y, name, words) in enumerate(((3.45, "four treated", "powder in water"), (1.15, "four controls", "no powder"))):
        col = MARK if r == 0 else GREY
        box(c, 0.05, y - 0.35, 13.4, y + 1.75, col, tint(col, 0.95), 0.8)
        say(c, 0.25, y + 1.05, [bold(name), words], pos="right", color=col)
        for k in range(4):
            mouse(c, 3.95 + 1.13 * k, y + 0.35, 0.66, col)
            mouse(c, 9.1 + 1.13 * k, y + 0.35, 0.66, col, ill=r == 1)
        c.arrow((7.8, y + 0.65), (8.35, y + 0.65), color=GREY, width=1.8)
        say(c, 11.0, y - 0.05, "alive" if r == 0 else "dead", color=col)
    say(c, 13.4, 0.35, "at 3.45 in the morning, from the diary of Heatley", pos="left", color=GREY)
