"""E1, Chapter 10, fig:glu-fingers-glued. What the poison centre advises for skin and for eyes."""

from _e1 import WATER, page
from _e1_01 import SKIN, rod, stream, tap, union
from _e1_10 import arc, area, box, tint, words

from chb.figlib import FILL, FULL, figure


def eye(c, p, s=1.0):
    """An open eye with its middle at p."""
    c.path(arc((p[0], p[1] - 0.55 * s), 1.15 * s, 1.15 * s, 28.6, 151.4) + arc((p[0], p[1] + 0.55 * s), 1.15 * s, 1.15 * s, 208.6, 331.4), closed=True, color="ink",
           width=1.1, fill="white", layer=FILL)
    c.circle(p, 0.42 * s, color="ink", width=0.8, fill="#7C9CB0", layer=FILL)
    c.circle(p, 0.19 * s, color=None, fill="ink", layer=FILL)


@figure("e1-10-fingers-glued", size=(FULL, 2.5), kind="story",
        alt="Left, skin: two fingers that hold on to each other lie in a bowl of water with bubbles of soap. The words: do not pull; warm soapy water or oil, it can take hours. Right, an eye: water "
            "runs from a tap over an open eye. The words: running water, at least 15 minutes; do not force the lids; call the poison centre, and see a doctor.")
def fingers(c):
    page(c, FULL, 2.5)
    for x, t in ((0.1, "skin"), (6.85, "an eye")):
        c.rounded_rect(x, 0.15, x + 6.4, 6.15, 0.15, color="muted", width=0.8)
        words(c, x + 0.25, 5.75, t, pos="right", gap=0)
    x = 3.3
    area(c, [(x - 2.0, 3.9), (x + 2.0, 3.9), (x + 1.4, 2.35), (x - 1.4, 2.35)], tint(WATER, 0.72))
    union(c, [rod((x - 0.75, 5.1), -58, 1.75, 0.24), rod((x + 0.75, 5.1), 238, 1.75, 0.24)], SKIN)
    c.path([(x - 2.2, 4.4), (x - 1.4, 2.3), (x + 1.4, 2.3), (x + 2.2, 4.4)], color="ink", width=1.4)
    c.segment((x - 2.0, 3.9), (x + 2.0, 3.9), color=WATER, width=1.0)
    for a, b, r in ((-1.45, 3.95, 0.16), (-1.15, 4.05, 0.2), (1.2, 4.0, 0.2), (1.55, 3.95, 0.14), (-0.95, 3.2, 0.1), (1.0, 3.0, 0.12)):
        c.circle((x + a, b), r, color=WATER, width=0.7, fill="white")
    words(c, x, 1.15, ["Do not pull.", "Warm soapy water, or oil from the", "kitchen: it can take hours."])
    x = 10.05
    tap(c, (x, 5.3), 0.55)
    stream(c, x, 2.05, 5.3, 0.32)
    eye(c, (x, 3.3), 1.15)
    for a in (-0.62, -0.4, 0.4, 0.62):
        c.path([(x + a, 3.75 - abs(a) / 3), (x + 1.12 * a, 3.3), (x + a, 2.85 + abs(a) / 3)], color=WATER, width=1.2)
    for a, b in ((-0.75, 2.4), (-0.55, 2.15), (0.6, 2.4), (0.8, 2.1)):
        c.circle((x + a, b), 0.07, color=WATER, width=0.7, fill=tint(WATER, 0.6))
    words(c, x, 1.15, ["Running water, at least 15 minutes.", "Do not force the lids. Call the poison", "centre, and see a doctor."])
    assert box
