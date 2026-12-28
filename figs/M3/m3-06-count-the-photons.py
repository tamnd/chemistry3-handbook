"""M3, Chapter 6, fig:jnc-count. Ten electrons, five photons, and where the energy goes (@ex:jnc-photons)."""

from _m3_06 import (
    ELECTRON,
    FILL,
    FULL,
    GLOW,
    METAL,
    dot,
    figure,
    lamp,
    page,
    say,
    visible,
    wave,
)

COLOURS = "real"
LIGHT = 0.5 * 2.67 / 3.0
assert round(LIGHT, 3) == 0.445


@figure("m3-06-count-the-photons", size=(FULL, 2.7), kind="drawing",
        alt="Ten blue dots in a row go into a clear lamp, and ten come out. Five wavy blue arrows leave upward. A bar below shows the energy: 27 milliwatts of light, a little less than half, and "
            "33 milliwatts of heat.")
def count(c):
    page(c, FULL, 2.7)
    blue = visible(467)
    x, y = 6.65, 2.9
    lamp(c, x, y, 1.5, blue, legs=0.35)
    c.path([(0.5, y - 0.38), (x - 0.3, y - 0.38)], color=METAL, width=1.8)
    c.path([(x + 0.3, y - 0.38), (12.6, y - 0.38)], color=METAL, width=1.8)
    for i in range(10):
        dot(c, 0.8 + 0.42 * i, y - 0.38, r=0.13)
        dot(c, x + 1.75 + 0.42 * i, y - 0.38, r=0.13)
    c.path([(4.95, y - 0.38), (5.75, y - 0.38)], color=ELECTRON, width=1.4, arrow="->")
    for i in range(5):
        d = i - 2
        wave(c, (x + 0.42 * d, y + 1.75 - 0.12 * abs(d)), (x + 0.95 * d, y + 3.1 - 0.12 * abs(d)), blue, n=3, size=0.1)
    say(c, 2.7, y + 0.2, "10 electrons in")
    say(c, 10.3, y + 0.2, "10 electrons out")
    say(c, x + 2.5, y + 2.6, "5 photons", pos="right")
    a, b, w = 1.2, 12.1, 0.55
    m = a + (b - a) * LIGHT
    c.polygon([(a, 0.95), (m, 0.95), (m, 0.95 + w), (a, 0.95 + w)], color="ink", width=0.8, fill="#BFDBFE", layer=FILL)
    c.polygon([(m, 0.95), (b, 0.95), (b, 0.95 + w), (m, 0.95 + w)], color="ink", width=0.8, fill=GLOW, layer=FILL)
    say(c, (a + m) / 2, 0.95 + w / 2, "light, 27 mW")
    say(c, (b + m) / 2, 0.95 + w / 2, "heat, 33 mW")
    say(c, (a + b) / 2, 0.5, "the energy that the source pays, 60 mW")
