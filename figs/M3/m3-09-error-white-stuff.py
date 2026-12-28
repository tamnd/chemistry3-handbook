"""M3, Chapter 9, fig:lum-error-white. The wrong idea of white paper and what is there."""

import numpy as np
from _m3_09 import BACK, FILL, cross, hook, page, ray, words

from chb.figlib import FULL, figure

H = 2.4
COLOURS = "real"


@figure("m3-09-error-white-stuff", size=(FULL, H), kind="drawing",
        alt="Left, crossed out: thick fibres with small white grains of paint inside. Right, with a tick: clear fibres with air between them, and a ray of light that turns back at the faces of the fibres again and again and "
            "leaves at the top.")
def white(c):
    page(c, FULL, H)
    g = np.random.default_rng(4)
    for i, x0 in enumerate((0.5, 7.2)):
        for j in range(4):
            y = 1.35 + 0.82 * j
            c.rounded_rect(x0 + 0.12 * (j % 2), y, x0 + 5.6 + 0.12 * (j % 2), y + 0.55, 0.27, color="#A08A5B", width=0.9, fill="#D8C08A" if i == 0 else "#EEF6F8", layer=BACK)
            if i == 0:
                for k in range(15):
                    c.circle((x0 + 0.45 + 0.34 * k + 0.05 * g.normal(), y + 0.275 + 0.1 * g.uniform(-1, 1)), 0.07, color="#8B7A4B", width=0.6, fill="#FFFFFF", layer=FILL)
    cross(c, 0.75, 5.65, 0.17)
    words(c, 1.1, 5.65, "white paint in the fibres", pos="right", gap=0)
    hook(c, 7.45, 5.65, 0.19)
    words(c, 7.8, 5.65, "clear fibres, and air between them", pos="right", gap=0)
    ray(c, [(8.7, 5.2), (9.0, 4.36), (9.1, 3.81), (9.35, 3.54), (9.75, 3.81), (10.0, 3.54), (10.15, 2.99), (10.4, 2.72), (10.8, 2.99), (10.95, 3.54), (11.2, 3.81), (11.35, 4.36), (11.65, 5.2)], width=2.0)
    ray(c, [(9.35, 3.54), (9.55, 2.99), (9.7, 2.72), (9.85, 2.17)], width=1.0, tip=False)
    ray(c, [(9.85, 2.17), (10.0, 1.9), (10.1, 1.35), (10.3, 0.75)], width=1.0)
    words(c, 3.35, 0.65, "wrong")
    words(c, 12.6, 0.65, "right", pos="left", gap=0)
