"""P4, Chapter 13, fig:jum-jet-meets-jet. Two streams, one mixer, and a tube on which the lengths are ages."""

from _p4_13 import FORMED, FULL, HIDDEN, UNDER, USED, fade, math, page, tint, tube, way

from chb.figlib import figure

SPEED, K = 10.0, 223.0                                # m/s and 1/s, ex:jum-flow
assert [round(100 * math.exp(-K * d / 100 / SPEED)) for d in (1, 2, 5)] == [80, 64, 33]


@figure("p4-13-jet-meets-jet", size=(FULL, 2.2), kind="apparatus",
        alt="Two thin streams, one blue and one orange, come together in a small round mixing piece. From there one tube runs to the right. The liquid is dark purple near "
            "the mixer and gets paler along the tube. Marks at 0, 1, 2, 3, 4 and 5 centimetres carry the ages 0 to 5 milliseconds.")
def jets(c):
    page(c, FULL, 2.2)
    y, r, x0, x1 = 3.1, 0.38, 3.35, 12.7
    x = lambda d: x0 + 1.75 * d
    for s, colour, words in ((1, USED, "A"), (-1, FORMED, "B")):
        c.path([(0.4, y + s * 1.55), (1.5, y + s * 1.55), (2.75, y + s * 0.25)], color=tint(colour, 0.45), width=9, layer=UNDER)
        way(c, (0.45, y + s * 1.55), (1.2, y + s * 1.55), color=colour, width=1.3)
        c.text((0.2, y + s * 1.55), words, pos="center", color=colour)
    fade(c, x0 - 0.1, x1, y, r, HIDDEN, lambda u: math.exp(-K * (u * (x1 - x0) / 1.75) / 100 / SPEED))
    tube(c, x0 - 0.1, x1, y, r)
    c.circle((3.0, y), 0.52, n=60, width=1.2, fill=tint(HIDDEN, 0.3))
    c.text((3.0, y + 0.95), "mixer", pos="center")
    way(c, (12.35, y), (13.3, y), width=1.4)
    c.text((9.6, y + 0.95), "10 m in each second", pos="center")
    for d in range(6):
        c.segment((x(d), y - r), (x(d), y - r - 0.25), width=1.0)
        c.text((x(d), y - r - 0.55), f"{d} cm", pos="center")
        c.text((x(d), y - r - 1.25), f"{d} ms", pos="center", color=HIDDEN)
        assert round(d / 100 / SPEED * 1000, 6) == d
    c.text((8.0, 0.35), "upper row: the length, lower row: the age of the mixture", pos="center", color="muted")
