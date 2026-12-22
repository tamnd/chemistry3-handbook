"""P2, Chapter 2, fig:sol-misconception. Three drawings of salt water; the reader chooses the right one."""

from _p2_02 import places
from _p2_02_prob import KIND, box, disc

from chb.figlib import FULL, figure

N = 6
RA, RB = KIND["Na+"][0], KIND["Cl-"][0]


@figure("p2-02-misconception-nacl-molecules", size=(FULL, 2.35), kind="particles",
        alt="Three boxes with six sodium and six chlorine particles each. In (a) they stick together in six pairs, a plus "
            "beside a minus. In (b) all twelve are apart, and each has a plus or a minus. In (c) all twelve are apart, and "
            "none has a sign.")
def misconception(c):
    w, h = 8.0, 6.6
    for k, tag in enumerate("abc"):
        x = k * (w + 1.0)
        box(c, x, 0, x + w, h)
        c.text((x + 0.2, h + 0.55), f"({tag})", pos="right", gap=0)
        if tag == "a":
            for i, p in enumerate(places(x + 0.1, 0.1, x + w - 0.1, h - 0.1, [RA + RB] * N, seed=5, gap=0.1)):
                up = 0.35 * (i % 3 - 1)
                disc(c, (p[0] - RB, p[1] - up), "Na+")
                disc(c, (p[0] + RA, p[1] - up), "Cl-")
        else:
            names = ["Na+"] * N + ["Cl-"] * N
            spots = places(x + 0.1, 0.1, x + w - 0.1, h - 0.1, [KIND[n][0] for n in names], seed=7 + k, gap=0.3)
            for n, p in zip(names, spots, strict=True):
                disc(c, p, n, bare=tag == "c")
    disc(c, (6.0, -1.0), "Na+", bare=True)
    c.text((6.7, -1.0), "sodium", pos="right", gap=0)
    disc(c, (12.0, -1.0), "Cl-", bare=True)
    c.text((12.8, -1.0), "chlorine", pos="right", gap=0)
    c.text((18.6, -1.0), "the water is not drawn", pos="right", gap=0, color="muted")
