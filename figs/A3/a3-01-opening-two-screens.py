"""A3, Chapter 1, fig:ins-opening. One bottle of water and two machines, which show 0.2134 and 0.2."""

from _a3 import STRUT, model, page
from _a3_01 import BODY, screen
from chb.figlib import FULL, figure, tint


@figure("a3-01-opening-two-screens", size=(FULL, 2.2), kind="drawing",
        alt="A bottle with pale blue water stands in the middle. An arrow goes from it to a large machine on the left, whose screen "
            "shows 0.2134, and another arrow to a small machine on the right, whose screen shows 0.2.")
def two(c):
    page(c, FULL, 2.2)
    x = 6.73
    c.polygon([(x - 0.75, 0.8), (x + 0.75, 0.8), (x + 0.75, 3.0), (x - 0.75, 3.0)], fill="#BFDDF7", color="#BFDDF7", width=0.2)
    c.path([(x - 0.25, 4.6), (x - 0.25, 4.0), (x - 0.75, 3.4), (x - 0.75, 0.8), (x + 0.75, 0.8), (x + 0.75, 3.4), (x + 0.25, 4.0), (x + 0.25, 4.6)],
           color="#5B6472", width=1.6)
    c.polygon([(x - 0.33, 4.6), (x + 0.33, 4.6), (x + 0.33, 4.95), (x - 0.33, 4.95)], fill="#9CA3AF", color="#5B6472", width=1.0)
    c.text((x, 0.4), STRUT + "one bottle of water")
    c.rounded_rect(0.3, 0.8, 4.4, 4.0, 0.2, fill=tint(BODY, 0.88), color=BODY, width=1.4)
    screen(c, 1.9, 3.1, "0.2134", w=2.3)
    for k in range(3):
        for j in range(2):
            c.circle((3.5 + 0.4 * j, 2.75 + 0.35 * k), 0.1, n=20, fill="white", color=BODY, width=0.9)
    c.rounded_rect(0.8, 1.1, 2.2, 2.2, 0.08, fill="white", color=BODY, width=1.0)
    c.text((2.35, 0.4), STRUT + "the first machine")
    c.rounded_rect(9.9, 0.8, 12.1, 2.9, 0.2, fill=tint(BODY, 0.88), color=BODY, width=1.4)
    screen(c, 11.0, 2.3, "0.2", w=1.4, h=0.7)
    c.rounded_rect(10.5, 1.05, 11.5, 1.6, 0.08, fill="white", color=BODY, width=1.0)
    c.text((11.0, 0.4), STRUT + "the second machine")
    c.arrow((x - 1.0, 2.2), (4.6, 2.2), color="ink", width=1.0)
    c.arrow((x + 1.0, 2.2), (9.7, 2.2), color="ink", width=1.0)
    model(c, 13.3, 5.2)
