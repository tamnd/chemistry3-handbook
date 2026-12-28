"""P8, How to use this book, fig:p8-how-we-draw. Six things that come back in the pictures of the volume."""

from _p8_12 import EDGE, arrow, grain, page, words
from _p8_ball import coat, cut, oil_drop, pool, soap
from _p8_seats import ball, solid

from chb.figlib import FULL, figure

BLUE, ORANGE = "#1D4ED8", "#C2410C"
W, H = 4.42, 3.3


@figure("p8-00-how-we-draw", size=(FULL, 2.7), kind="map",
        alt="Six boxes. Water: a pale blue ground with a dark blue line as its edge. Oil: a yellow drop with a brown edge. A soap: a red "
            "head with a minus and a yellow zigzag as its tail. A ball of soap: a ring of heads with the tails inside. A solid with "
            "seats: a grey block with five hollows, three of them with a green ball, and two pale balls above. Two grains: grey balls, "
            "with blue arrows that pull them together and orange arrows that push them apart.")
def views(c):
    page(c, FULL, 2.7)
    at = [(0.06 + k % 3 * (W + 0.04), 3.48 - k // 3 * 3.4) for k in range(6)]
    for x, y in at:
        c.rounded_rect(x, y, x + W - 0.06, y + H, 0.14, color="light", width=1.0)
    x, y = at[0]
    pool(c, x + 0.4, y + 0.85, x + W - 0.46, y + 2.2)
    words(c, x + W / 2, y + 2.6, "edge", colour=EDGE)
    x, y = at[1]
    oil_drop(c, (x + W / 2, y + 1.95), 0.85)
    x, y = at[2]
    end = soap(c, (x + 1.1, y + 1.95), 0, length=1.9, r=0.26, width=1.6, swing=0.08)
    words(c, x + 1.1, y + 1.35, "head")
    words(c, (x + 1.1 + end[0]) / 2 + 0.2, y + 1.35, "tail")
    x, y = at[3]
    cut(c, (x + W / 2, y + 2.0), 14, length=0.72, r=0.14)
    x, y = at[4]
    for k, m in enumerate(solid(c, x + 0.6, x + W - 0.66, y + 1.65, 5, r=0.24, depth=0.8)):
        if k in (0, 2, 3):
            ball(c, *m, 0.24)
    ball(c, x + 1.3, y + 2.65, 0.24, sits=False)
    ball(c, x + 3.4, y + 2.45, 0.24, sits=False)
    x, y = at[5]
    for s, m in ((1, x + 1.15), (-1, x + W - 1.21)):
        grain(c, m, y + 1.95, 0.55)
        arrow(c, (m + s * 0.6, y + 2.12), (m + s * 0.98, y + 2.12), BLUE, width=1.8)
        arrow(c, (m - s * 0.6, y + 1.78), (m - s * 0.98, y + 1.78), ORANGE, width=1.8)
    words(c, x + W / 2 - 0.03, y + 2.75, "pull", colour=BLUE)
    words(c, x + W / 2 - 0.03, y + 1.15, "push", colour=ORANGE)
    for (x, y), t in zip(at, ("water", "oil", "a soap molecule", "a ball of soap, cut open", "a solid with seats", "two grains"), strict=True):
        words(c, x + W / 2 - 0.03, y + 0.4, t)
