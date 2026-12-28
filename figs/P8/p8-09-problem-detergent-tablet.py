"""P8, Chapter 9: a grain of soap in water, cut open, with five numbered layers."""

from _p8_09 import EDGE, FULL, GREY, figure, math, page, pool, tint, words

SHADE = (0.45, 0.72, 0.5, 0.78, 0.9)         # greys that say nothing about the state
OUT = (1.05, 1.75, 2.1, 2.95, 3.75)          # how far each layer reaches to the right of the middle


def edge(m, r, k):
    """A round but not even border."""
    return [(m[0] + 1.5 * r * math.cos(t) * (1 + 0.035 * math.sin(3 * t + k)), m[1] + 0.68 * r * math.sin(t) * (1 + 0.04 * math.sin(2 * t + 0.7 * k)))
            for t in (2 * math.pi * i / 120 for i in range(120))]


@figure("p8-09-problem-detergent-tablet", size=(FULL, 2.5), kind="drawing",
        alt="A grain in water, cut open. Five layers lie round each other like the skins of an onion. They have the numbers 1 in the middle to 5 at the "
            "outside. Around them is water.")
def grain(c):
    page(c, FULL, 2.5)
    pool(c, 0.15, 0.15, 13.3, 6.2, skin=False, light=0.9)
    m = (6.5, 3.17)
    for k in range(4, -1, -1):
        c.path(edge(m, OUT[k], k), closed=True, color="ink", width=1.0, fill=tint(GREY, SHADE[k]))
    last = 0
    for k, r in enumerate(OUT):
        x = m[0] + 1.5 * (r + last) / 2 if k else m[0]
        words(c, x, m[1], str(k + 1))
        last = r
    words(c, 1.3, 5.6, "water", colour=EDGE)
    words(c, 13.1, 5.75, "70 °C", pos="left")
