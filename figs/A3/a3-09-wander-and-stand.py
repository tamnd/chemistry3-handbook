"""A3, Chapter 9, fig:clm-wander. A narrow band, and the same band after a pause."""

from _a3_09 import STREAM, guest, np, page, tint, tube, words
from chb.figlib import FULL, figure

H = 2.6


@figure("a3-09-wander-and-stand", size=(FULL, H), kind="particles",
        alt="Two pieces of tube. In the upper one sixty molecules form a narrow band. In the lower one, after a pause without a stream, the same "
            "sixty molecules form a band about four times as wide around the same middle.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(3)
    z = rng.normal(0, 1, 60)
    v = rng.uniform(-0.5, 0.5, 60)
    for y, s, name in ((4.6, 0.28, "the pump stops"), (1.5, 1.15, "a long pause later")):
        tube(c, 0.7, 12.8, y, 1.4, fill=tint(STREAM, 0.9))
        for a, b in zip(z, v, strict=True):
            guest(c, 6.75 + s * a, y + 1.05 * b, 0, 0.085)
        words(c, 0.9, y + 1.1, name, pos="right")
        c.segment((6.75, y - 0.85), (6.75, y + 0.85), color="ink", width=0.8, dash="dashed")
    c.arrow((9.6, 3.55), (9.6, 2.75), color="ink", width=1.3)
    words(c, 9.85, 3.15, "nobody pushed", "mutedtext", "right")
