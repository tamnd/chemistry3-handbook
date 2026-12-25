"""A3, Chapter 8, fig:ppr-lamp. The closed box, the lamp, the glowing layer and the shadow."""

from _a3_08 import GREY, RIGHT, field, lines, page, tint, words

from chb.figlib import FULL, figure

H = 3.1


@figure("a3-08-plate-under-a-lamp", size=(FULL, H), kind="apparatus",
        alt="A closed box in section. A lamp at the top left sends violet arrows to a plate on the floor. Its layer glows green and sends green arrows up to a "
            "window. One dark spot on the plate sends nothing. An eye looks from outside through the window, which stops the light of the lamp.")
def lamp(c):
    page(c, FULL, H)
    violet, green = "#6D28D9", "#15803D"
    c.polygon([(0.6, 0.7), (10.0, 0.7), (10.0, 6.2), (0.6, 6.2)], fill=tint("#111827", 0.82), color="ink", width=2.0)
    c.segment((5.2, 6.2), (8.8, 6.2), color=RIGHT, width=5.0)
    words(c, 9.05, 6.65, "window", RIGHT, "right")
    c.rounded_rect(1.1, 5.2, 3.3, 5.7, 0.2, color=violet, width=1.4, fill=tint(violet, 0.6))
    words(c, 2.2, 6.65, "lamp", violet)
    field(c, 1.6, 1.15, 9.2, 1.5, tint(green, 0.35), layer=0)
    field(c, 1.6, 0.95, 9.2, 1.15, tint(GREY, 0.4), layer=0)
    field(c, 5.0, 1.15, 6.0, 1.5, "#1F2937", layer=0)
    for x in (2.6, 4.0, 5.5, 7.0, 8.2):
        c.arrow((2.3 + 0.12 * x, 5.1), (x, 1.65), color=violet, width=1.1, dash="densely dashed")
    for x in (3.4, 4.6, 6.6, 7.7, 8.8):
        c.arrow((x, 1.6), (min(max(6.9 + 0.45 * (x - 6.4), 5.5), 8.4), 5.95) if x > 4.5 else (x + 0.9, 4.0), color=green, width=1.3)
    c.path([(6.2, 7.0), (6.6, 7.3), (7.0, 7.4), (7.4, 7.3), (7.8, 7.0), (7.4, 6.75), (7.0, 6.68), (6.6, 6.75)], color="ink", width=1.2, closed=True)
    c.circle((7.0, 7.02), 0.2, fill="ink", color="ink", width=0.5)
    c.arrow((10.9, 1.8), (6.1, 1.35), color="ink", width=0.9)
    lines(c, 11.0, 2.0, ("a shadow:", "caffeine takes", "up the light"), pos="right")
    lines(c, 10.4, 4.6, ("the layer glows", "green"), green, "right")
