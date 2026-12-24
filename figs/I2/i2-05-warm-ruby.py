"""I2, Chapter 5, fig:hue-warm. One ruby at 27, 300 and 600 degrees: the same stone, three curves, three colours."""

import numpy as np
from _i2_05 import Strip, W, colour, page, square, stone
from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("ruby-27", 27, 562, "#0F6868"), ("ruby-300", 300, 568, "#B45309"), ("ruby-600", 600, 578, "#BE123C"))


@figure("i2-05-warm-ruby", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="Three measured curves of one ruby from 400 to 700 nm at 27, 300 and 600 degrees Celsius. The top of the first band moves from 562 over 568 to 578 nm and the bands become wider. On the right three "
            "squares with the computed colour of a thick layer: red at 27 degrees, grey-brown at 300, greenish grey at 600.")
def warm_ruby(c):
    page(c, FULL, 2.5)
    s = Strip(c, 0.6, 8.9)
    high = max(stone(name)[(W >= 400) & (W <= 700)].max() for name, *_ in ROWS)
    for k, (name, celsius, nm, hue) in enumerate(ROWS):
        a = stone(name)
        s.curve(1.7, 5.7, a, high, color=hue)
        y = 4.9 - 1.45 * k
        square(c, 10.1, y, colour(np.power(10.0, -2 * a / a[(W >= 400) & (W <= 700)].max())), 1.0)
        c.segment((9.2, y), (9.5, y), color=hue, width=2.4)
        c.text((10.8, y + 0.22), rf"\strut {celsius} °C", pos="right", gap=0)
        c.text((10.8, y - 0.25), rf"\strut top at {nm} nm", pos="right", gap=0, color="muted")
    c.segment((0.6, 1.7), (0.6, 5.9), width=1.0)
    s.rainbow(1.15, 1.6)
    s.ticks(1.1)
    c.text((4.7, 0.28), r"\strut upright: light taken away (absorbance)", gap=0, color="muted")
