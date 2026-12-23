"""S2, Chapter 4, fig:boa-line-before-and-after. The line in the evening and the ice in the morning."""

import numpy as np
from _s2 import SKY, Art, box, page, strip, the_sun
from _s2_04 import cup

from chb.figlib import FULL, figure

COLOURS = "real"
MOON = np.array([*[(0.75 * np.cos(t), 0.75 * np.sin(t)) for t in np.linspace(1.0, 5.3, 30)], *[(0.32 + 0.6 * np.cos(t), 0.12 + 0.62 * np.sin(t)) for t in np.linspace(5.0, 1.35, 24)]])


@figure("s2-04-line-before-and-after", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures of the same clear cup with a red line on it. One, in the evening with the Moon behind a window: the water stands at "
            "the line. Two, in the morning with the Sun: the cup holds ice, the ice stands over the line, and in its middle it has a small "
            "hill.")
def line_before_and_after(c):
    page(c, FULL, 2.6)
    for k, b in enumerate(strip(c, 2, FULL, 2.6, top=1.5)):
        a = Art(c)
        a.shape(box(b[0] + 4.3, b[1] + 3.0, b[2] - 0.45, b[3] - 0.45, 0.08), "#2F4374" if k == 0 else SKY, "#7A4B22", 4.0)
        m = ((b[0] + b[2] + 3.85) / 2, (b[1] + b[3] + 2.55) / 2)
        if k == 0:
            a.shape(MOON + m, "#FFE9A0", "#E8A317", 1.0)
        else:
            the_sun(Art(c, m, 0.72))
        cup(Art(c, (b[0] + 2.35, b[1] + 0.75), 1.95), 1.31 if k else 1.2, bool(k))
