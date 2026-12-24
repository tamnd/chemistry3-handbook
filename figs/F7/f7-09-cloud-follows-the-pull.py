"""F7, Chapter 9, fig:see-cloud. The same field pulls the cloud of a short and of a long molecule."""

import math

from _f7 import page
from _f7_08 import tint
from _f7_09 import LESS, pair, pull

from chb.figlib import FULL, figure


def cloud(c, at, a, b, **kw):
    c.path([(at[0] + a * math.cos(t / 20 * math.pi), at[1] + b * math.sin(t / 20 * math.pi)) for t in range(40)], closed=True, **kw)


@figure("f7-09-cloud-follows-the-pull", size=(FULL, 2.7), kind="drawing",
        alt="A molecule of carbon dioxide with short bonds and one with long bonds, in the same field that points to the right. The cloud of electrons of each has moved to the left from its place of rest, a little in the short molecule and more in the long one. The dipole arrow points right, and it is longer for the long molecule.")
def two(c):
    page(c, FULL, 2.7)
    for x, long, move, words in ((3.3, 0.8, 0.16, "bonds short"), (10.1, 1.15, 0.4, "bonds long")):
        a, b, y = 1.45 * long + 0.35, 0.62 + 0.12 * long, 3.95
        c.text((x, 6.4), words)
        cloud(c, (x - move, y), a, b, color=None, fill=tint(LESS, 0.78))
        cloud(c, (x, y), a, b, color="muted", width=1.0, dash="dashed")
        pair(c, (x, y), "OCO", long=long, r=0.24)
        c.arrow((x - 0.8, 5.45), (x + 0.8, 5.45), color="ink", width=2.8)
        c.text((x + 0.95, 5.45), "field", pos="right", gap=0, size="small")
        pull(c, (x, 2.2), (1, 0), 4.2 * move)
        c.text((x, 1.75), "dipole arrow", size="small", color="mutedtext")
    c.text((6.73, 0.9), "broken line: the cloud with no field", size="small", color="mutedtext")
    c.text((6.73, 0.35), "blue: the cloud of electrons in the field", size="small", color=LESS)
