"""A3, Chapter 9, fig:clm-slow. The part in the stream has run ahead of the part in the grain."""

from _a3_09 import GRAIN, SECOND, STREAM, field, guest, math, np, page, tint, words
from chb.figlib import FULL, figure

H = 2.9


@figure("a3-09-slow-to-let-go", size=(FULL, H), kind="particles",
        alt="A band of stream over a band of grain. The molecules in the stream crowd around a place far to the right, and those in the grain around "
            "a place farther to the left. A hill is drawn above the stream and one below the grain, and their middles are apart. Arrows show the "
            "stream.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(8)
    field(c, 0.4, 3.7, 13.1, 5.0, tint(STREAM, 0.85))
    field(c, 0.4, 2.2, 13.1, 3.7, tint(GRAIN, 0.6))
    c.segment((0.4, 3.7), (13.1, 3.7), color=GRAIN, width=1.4)
    bell = lambda x, m: math.exp(-((x - m) / 1.25) ** 2 / 2)
    xs = np.linspace(0.6, 12.9, 160)
    c.path([(x, 5.15 + 1.35 * bell(x, 8.2)) for x in xs], color=STREAM, width=1.6)
    c.path([(x, 2.05 - 1.35 * bell(x, 5.4)) for x in xs], color=SECOND, width=1.6, dash="densely dashed")
    for m, y in ((8.2, 4.35), (5.4, 2.95)):
        for x in np.clip(rng.normal(m, 1.2, 24), 0.8, 12.8):
            guest(c, x, y + rng.uniform(-0.42, 0.42), 0, 0.09)
    for x in (1.2, 2.6, 11.4):
        c.arrow((x, 4.35), (x + 1.0, 4.35), color=STREAM, width=1.3)
    words(c, 0.6, 5.4, "in the stream: ahead", STREAM, "right")
    words(c, 12.9, 1.7, "in the grain: not yet let go", SECOND, "left")
    c.segment((8.2, 3.7), (8.2, 6.5), color=STREAM, width=0.8, dash="dashed")
    c.segment((5.4, 0.7), (5.4, 3.7), color=SECOND, width=0.8, dash="dashed")
