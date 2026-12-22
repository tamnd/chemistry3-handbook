"""F3, Chapter 13, fig:con-ball-and-water. The ball and a litre of water, both to the same scale."""

from _f3_13 import FIRST, READ, WIDE, shiny, tint

from chb.figlib import FULL, figure

MM = 0.05                                 # cm on the page for 1 mm: half of the true size
assert f"{WIDE:.0f} {FIRST['mass'][0]:.1f}" == "94 1000.1"


@figure("f3-13-ball-and-water", size=(FULL, 2.35), kind="drawing",
        alt="A shining ball of silicon, 94 millimetres wide, beside a cube of water with edges of 100 millimetres. The ball has 1000.1 grams "
            "and the water about 1000 grams.")
def ball_and_water(c):
    r = MM * WIDE / 2
    shiny(c, r, r, r)
    x, s, d = 7.2, MM * 100, 0.55
    blue = "#CFE0EC"
    c.polygon([(x, 0), (x + s, 0), (x + s, s), (x, s)], fill=blue, color=READ, width=0.7)
    c.polygon([(x, s), (x + s, s), (x + s + d, s + 0.35), (x + d, s + 0.35)], fill=tint(blue, 0.45), color=READ, width=0.7)
    c.polygon([(x + s, 0), (x + s + d, 0.35), (x + s + d, s + 0.35), (x + s, s)], fill=tint(READ, 0.6), color=READ, width=0.7)
    c.segment((-0.1, 0), (13.1, 0), width=0.8)
    c.arrow((r, -0.35), (0, -0.35), width=0.7)
    c.arrow((r, -0.35), (2 * r, -0.35), width=0.7)
    c.text((r, -0.72), "94 mm, 1000.1 g", pos="center")
    c.arrow((x + s / 2, -0.35), (x, -0.35), width=0.7)
    c.arrow((x + s / 2, -0.35), (x + s, -0.35), width=0.7)
    c.text((x + s / 2, -0.72), "100 mm, about 1000 g", pos="center")
    c.text((x + s / 2, s / 2), "one litre of water", pos="center")
