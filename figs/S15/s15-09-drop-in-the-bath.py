"""S15, Chapter 9, fig:mlr-drop-in-the-bath. One drop in a glass, a bucket, a tub and a pool. The still twin of
interactive/drop-in-the-bath."""

from _s15 import WATER, page
from _s15_09 import drop, tumbler, words

from chb.figlib import FILL, FULL, figure, tint

DROP = 0.05                                       # mL
PLACES = [("a glass", "0.2 L", 0.2, "250 ppm"), ("a bucket", "10 L", 10, "5 ppm"), ("a tub", "50 L", 50, "1 ppm"), ("a pool", "50,000 L", 50000, "0.001 ppm")]
for _, _, _v, _p in PLACES:
    assert abs(DROP / (1000 * _v) * 1e6 - float(_p.split()[0])) < 1e-9


@figure("s15-09-drop-in-the-bath", size=(FULL, 2.2), kind="drawing",
        alt="A drop falls into four vessels. " + " ".join(f"{n[0].upper() + n[1:]} with {t}: {p}." for n, t, _, p in PLACES) + " The sizes are not to scale.")
def f(c):
    page(c, FULL, 2.2)
    y, blue = 1.7, tint(WATER, 0.8)
    xs = (1.35, 4.4, 7.75, 11.45)
    tumbler(c, xs[0], y, 1.1, 1.4, 0.7)
    x = xs[1]                                     # the bucket
    c.path([(x - 0.7, y), (x + 0.7, y), (x + 0.92, y + 1.45), (x - 0.92, y + 1.45)], closed=True, color=None, fill=blue, layer=FILL)
    c.segment((x - 0.92, y + 1.45), (x + 0.92, y + 1.45), color=WATER, width=0.8)
    c.path([(x - 1.0, y + 2.0), (x - 0.7, y), (x + 0.7, y), (x + 1.0, y + 2.0)], width=1.3)
    x = xs[2]                                     # the tub
    c.path([(x - 1.1, y + 0.1), (x + 1.1, y + 0.1), (x + 1.3, y + 1.2), (x - 1.3, y + 1.2)], closed=True, color=None, fill=blue, layer=FILL)
    c.segment((x - 1.3, y + 1.2), (x + 1.3, y + 1.2), color=WATER, width=0.8)
    c.path([(x - 1.45, y + 1.6), (x - 1.35, y + 1.6), (x - 1.1, y + 0.1), (x + 1.1, y + 0.1), (x + 1.35, y + 1.6), (x + 1.45, y + 1.6)], width=1.5)
    x = xs[3]                                     # the pool, cut through
    c.path([(x - 1.5, y + 0.9), (x - 1.5, y + 0.45), (x + 1.5, y), (x + 1.5, y + 0.9)], closed=True, color=None, fill=blue, layer=FILL)
    c.segment((x - 1.5, y + 0.9), (x + 1.5, y + 0.9), color=WATER, width=0.8)
    c.path([(x - 1.8, y + 1.1), (x - 1.5, y + 1.1), (x - 1.5, y + 0.45), (x + 1.5, y), (x + 1.5, y + 1.1), (x + 1.8, y + 1.1)], width=1.5)
    for x, v, (name, volume, _, part) in zip(xs, (1.75, 2.35, 1.95, 1.45), PLACES, strict=True):
        drop(c, x, y + v + 0.35, 0.13)
        words(c, x, 1.25, [name, volume])
        words(c, x, 0.36, part, color="#B45309")
    words(c, 11.45, 5.2, "sizes not to scale", color="mutedtext")
