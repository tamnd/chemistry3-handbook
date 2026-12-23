"""E1, Chapter 11, fig:led-quantum-dot-sizes. Three sizes of one substance, with their steps and colours; no scale."""

from _e1 import page
from _e1_11 import LIGHT, box, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-quantum-dot-sizes", size=(FULL, 2.3), kind="energy-profile",
        alt="Three dots of the same substance, small, middle and large. Beside each stands its step: high for the small dot, lower for the middle one, lowest for the "
            "large one. They give blue, green and red light.")
def dots(c):
    page(c, FULL, 2.3)
    for k, (size, name, n, step) in enumerate((("small", "blue", 1.5, 2.9), ("middle", "green", 2.3, 2.35), ("large", "red", 3.3, 1.8))):
        x = 1.5 + 4.35 * k
        s, col = 0.25, LIGHT[name]
        for i in range(-3, 4):
            for j in range(-3, 4):
                if i * i + j * j <= n * n:
                    c.circle((x + s * i, 3.0 + s * j), 0.115, fill=tint("#71717A", 0.4), color="ink", width=0.4)
        a = x + 1.05
        box(c, a, 1.35, a + 0.85, 1.55, fill=tint(col, 0.6), color=col)
        box(c, a, 1.55 + step, a + 0.85, 1.75 + step, fill=tint(col, 0.6), color=col)
        c.arrow((a + 0.3, 1.52 + step), (a + 0.3, 1.6), width=1.3)
        photon(c, (a + 0.5, 2.6), (a + 1.85, 2.6), col, waves=3)
        words(c, x, 0.65, size)
        words(c, a + 1.2, 3.05, name)
    words(c, FULL * 2.54 / 2, 5.4, "one substance, three sizes")
