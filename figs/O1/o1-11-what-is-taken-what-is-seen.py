"""O1, Chapter 11, fig:cjg-taken. The light that beta-carotene in hexane takes up, and the strip of light under it."""

import numpy as np
from _o1_11 import FAR, light, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
# Molar absorption coefficient in 1000 L/(mol cm): beta-carotene in hexane, PhotochemCAD at omlc.org (dixon2005)
CURVE = {380: 29.8, 390: 41.9, 400: 58.3, 410: 73.2, 420: 97.4, 430: 106.8, 440: 121.0, 451: 139.5, 460: 121.2, 466: 110.2, 470: 108.4, 478: 112.4,
         480: 110.8, 490: 76.1, 500: 32.7, 510: 11.0, 520: 3.4, 530: 2.2, 540: 2.1, 550: 1.4}


@figure("o1-11-what-is-taken-what-is-seen", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="A curve against the wavelength from 380 to 700 nanometres. It is high in the violet, blue and blue-green part, with tops at 451 and 478, and "
            "falls to almost nothing at 520. Under it a strip shows the colours: the green, yellow, orange and red part is not touched.")
def taken(c):
    page(c, FULL, H)
    f = ph.Frame(c, (380, 700), (0, 150), box=(1.5, 1.9, 12.9, 6.9))
    for nm in range(380, 700, 4):
        x0, x1 = f(nm, 0)[0], f(nm + 4, 0)[0]
        c.polygon([(x0, 1.45), (x1, 1.45), (x1, 1.85), (x0, 1.85)], fill=light(nm + 2), color=None)
    c.path([(1.5, 7.0), (1.5, 1.9), (13.0, 1.9)], color="ink", width=0.9)
    for v in (0, 50, 100, 150):
        c.segment(f(380, v), f(380, v) - np.array([0.1, 0]), color="ink", width=0.9)
        words(c, 1.28, f(380, v)[1], str(v), pos="left")
    for v in range(400, 701, 50):
        words(c, f(v, 0)[0], 1.1, str(v))
    words(c, 7.2, 0.45, "wavelength in nm", "mutedtext")
    c.path([tuple(f(*p)) for p in CURVE.items()], color=FAR, width=1.8)
    for nm in (451, 478):
        words(c, f(nm, 0)[0], f(0, CURVE[nm])[1] + 0.27, str(nm), FAR)
    words(c, f(420, 0)[0], f(0, 25)[1], "taken")
    words(c, f(600, 0)[0], f(0, 25)[1], "left over, and seen")
    words(c, 12.9, 6.6, "strength of the uptake, in 1000 L/(mol cm)", "mutedtext", "left")
