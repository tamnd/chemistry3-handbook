"""O1, Chapter 5, fig:trn-shares. A thousand molecules of butane at one moment, one dot for each, in the three valleys; and
one molecule followed through many moments. The rule of both pictures is the share e^{-E/RT} / sum (Metropolis steps)."""

import copy
import numpy as np
from _o1_05 import CENTRE, COLD, DEAR, RT, SHARE, butane_prices, page, ph, words

from chb.figlib import FULL, figure

H = 3.0
KEEP = 24                                       # one molecule: this number of moments between two dots of the drawing
rng = np.random.default_rng(5)


def walk(start, steps):
    """Turn each angle by a small random step; a step up is taken with the probability e^{-ΔE/RT}."""
    a = np.array(start, float)
    for _ in range(steps):
        b = (a + rng.uniform(-40, 40, a.shape)) % 360
        go = rng.random(a.shape) < np.exp(-(butane_prices(b) - butane_prices(a)) / RT)
        a = np.where(go, b, a)
    return a


crowd = walk(rng.uniform(0, 360, 1000), 6000)
valley = np.digitize(crowd, (120, 240))         # 0 gauche, 1 anti, 2 gauche
COUNT = [int((valley == k).sum()) for k in range(3)]
rng = np.random.default_rng(31)
at, path = 180.0, []
for step in range(240 * KEEP):
    new = (at + rng.uniform(-40, 40)) % 360
    if rng.random() < np.exp(-(butane_prices(new) - butane_prices(at)) / RT):
        at = new
    if step % KEEP == 0:
        path.append(at)
path = np.array(path)
PART = float(np.mean((path > 120) & (path < 240)))
assert COUNT == [147, 703, 150] and round(PART, 2) == 0.69 and abs(COUNT[1] / 1000 - SHARE[0]) < 0.03


@figure("o1-05-shares-not-shapes", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two pictures. On the left the curve of butane with a thousand dots, one for each molecule: most lie in the deep valley "
            "at 180 degrees, and about the same smaller number in each of the two valleys at 60 and 300 degrees. On the right the turn "
            "angle of one molecule at 240 moments: it stays near 180 degrees, then jumps to 60 or 300 and comes back.")
def shares_not_shapes(c):
    draw = copy.deepcopy(rng) # each language gets the same picture
    page(c, FULL, H)
    f = ph.Frame(c, (0, 360), (0, 34), box=(0.6, 1.35, 6.5, 6.4))
    f.axes("", "", xticks=range(0, 361, 60), yticks=[], over=0.0)
    f.curve(butane_prices, color=COLD)
    kick = draw.gamma(1.0, 1.0, 1000)
    for a, up in zip(crowd, kick, strict=True):
        p = f(a, butane_prices(a) + 0.7 + 3.4 * up)
        c.circle(p, 0.035, n=8, color=None, fill=CENTRE if 120 <= a < 240 else DEAR)
    for a, n in zip((60, 180, 300), COUNT, strict=True):
        c.text((f(a, 0)[0], 6.75), str(n))
    words(c, 3.55, 0.5, "turn angle in degrees")
    g = ph.Frame(c, (0, 240), (0, 360), box=(7.9, 1.35, 13.1, 6.4))
    g.axes("", "", xticks=[], yticks=(0, 60, 180, 300, 360), over=0.0)
    for k, a in enumerate(path):
        c.circle(g(k, a), 0.045, n=8, color=None, fill=CENTRE if 120 <= a < 240 else DEAR)
    words(c, 10.5, 0.5, "time")
    c.text((10.5, 6.75), "one molecule: turn angle in degrees")

