"""E1, Chapter 11, fig:led-lamp-cut-open. A stick of a lamp at a small current, and its layers."""

from _e1 import page
from _e1_11 import LIGHT, box, photon, words

from chb.figlib import FILL, FULL, figure, photo, tint


@figure("e1-11-lamp-cut-open", size=(FULL, 3.05), kind="photograph",
        alt="Above: a photograph of a yellow stick with a row of small bright blue-white points in it. Below: a drawing of the layers. Three blue chips sit on a "
            "strip of glass, a yellow layer covers them, blue and yellow arrows of light go out upward.")
def cut(c):
    page(c, FULL, 3.05)
    photo.show(c, photo.read("photos/led-filament"), width=12.7, at=(0.38, 7.55), credit=True)
    x0, x1 = 1.0, 8.6
    box(c, x0, 0.75, x1, 1.15, fill="#E0F2FE")
    c.path([(x0 + 0.1, 1.15), (x1 - 0.1, 1.15), (x1 - 0.25, 2.5), (x1 - 0.6, 2.75), (x0 + 0.6, 2.75), (x0 + 0.25, 2.5)], closed=True, color=LIGHT["yellow"],
           width=0.9, fill="#FDE68A", layer=FILL)
    for k in range(23):
        c.circle((x0 + 0.5 + 0.3 * k, 1.75 + 0.62 * ((k * 0.618) % 1)), 0.07, fill=LIGHT["yellow"], color=None)
    for k in range(3):
        x = 2.3 + 2.5 * k
        box(c, x - 0.45, 1.15, x + 0.45, 1.45, fill=tint(LIGHT["blue"], 0.45), color=LIGHT["blue"])
        photon(c, (x - 0.25, 1.55), (x - 0.4, 3.95), LIGHT["blue"], waves=8)
        photon(c, (x + 0.25, 1.55), (x + 0.38, 2.2), LIGHT["blue"], waves=2)
        c.circle((x + 0.4, 2.27), 0.1, fill=LIGHT["yellow"], color="ink", width=0.6)
        photon(c, (x + 0.45, 2.42), (x + 0.85, 3.95), LIGHT["yellow"], waves=4)
    c.segment((x1 + 0.05, 2.1), (9.3, 2.1), color="muted", width=0.6)
    words(c, 9.4, 2.1, ["yellow powder", "in a clear glue"], pos="right")
    c.segment((7.8, 1.3), (9.3, 1.3), color="muted", width=0.6)
    words(c, 9.4, 1.3, "blue chip", pos="right")
    c.segment((x1 + 0.02, 0.9), (9.3, 0.8), color="muted", width=0.6)
    words(c, 9.4, 0.78, "strip of glass", pos="right")
    words(c, 9.4, 3.5, "blue and yellow go out", pos="right")
