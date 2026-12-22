"""P2, Chapter 3, fig:hea-rossini-flame. The glass vessel in which Rossini burned hydrogen, drawn after Fig. 2 of his paper.

The heights and radii in cm are read from the scale line of that figure; the drawing is a new one.
"""

from _p2_03 import HEAT_OUT, WATER

from chb.figlib import BACK, FILL, FULL, figure, tint

TOP = 23.0


@figure("p2-03-rossini-flame", size=(FULL, 3.6), kind="apparatus",
        alt="A section of a glass vessel under water, about 20 centimetres high. Two thin tubes for the gases go down in "
            "the middle. The inner one ends in a small flame in a wider chamber. Below it is a chamber in which the water "
            "collects. From there a tube winds up around the middle in eight turns and leaves at the top. All of it stands "
            "in a pot, and the water in the pot covers the coil.")
def rossini_flame(c):
    c.view(-13.5, 19.5, -1.0, 24.0)
    c.path([(-9.0, 21.5), (-9.0, 0), (9.0, 0), (9.0, 21.5)], width=1.2)
    c.path([(-9.0, 0), (9.0, 0), (9.0, 19.6), (-9.0, 19.6)], closed=True, color=None, fill=tint(WATER, 0.78), layer=BACK)
    c.segment((-9.0, 19.6), (9.0, 19.6), color=WATER, width=0.8)
    # the coil: eight turns around the middle, its near half behind the chamber
    for i in range(8):
        y = 7.4 + 1.25 * i
        for s in (-1, 1):
            c.circle((s * 3.4, y + (0.3 if s < 0 else -0.3)), 0.36, width=0.7, fill="white", layer=FILL)
        c.segment((-3.1, y + 0.62), (3.1, y + 0.02), width=0.5, color="muted", layer=BACK)
        c.segment((-3.1, y - 0.02), (3.1, y - 0.62), width=0.5, color="muted", layer=BACK)
    # the vessel: a narrow neck, the reaction chamber, the waist and the condensing chamber
    side = [(0.75, 17.0), (0.75, 7.6), (1.5, 6.6), (1.5, 4.7), (1.0, 4.2), (1.5, 3.6), (1.5, 1.5), (0.9, 1.0)]
    ring = [(-x, y) for x, y in side] + [(x, y) for x, y in reversed(side)]
    c.path(ring, closed=True, width=1.0, fill="white", layer=FILL)
    c.path([(-1.44, 1.5), (-1.44, 1.62), (1.44, 1.62), (1.44, 1.5), (0.88, 1.06), (-0.88, 1.06)], closed=True, color=None,
           fill=WATER)
    # the foot
    c.path([(-1.9, 0.02), (1.9, 0.02), (1.9, 0.9), (-1.9, 0.9)], closed=True, width=0.7, fill="muted")
    # the way out: from the lower chamber to the coil, and from the coil to the top
    for line in ([(-1.3, 3.2), (-2.2, 3.4), (-3.4, 5.4), (-3.4, 7.6)], [(-3.4, 16.4), (-3.4, 18.0), (-2.6, 18.8), (-2.6, TOP)]):
        c.path(line, width=6.6, smooth=True, layer=FILL)
        c.path(line, width=5.2, smooth=True, color="white", layer=FILL)
    c.arrow((-2.6, 20.4), (-2.6, TOP + 0.6), width=1.0)
    # the two tubes for the gases, one inside the neck and one beside it
    c.path([(-0.22, 5.9), (-0.22, TOP), (0.22, TOP), (0.22, 5.9)], width=0.8, fill="white")
    c.path([(0.75, 16.4), (1.5, 16.9), (1.5, TOP), (1.05, TOP), (1.05, 17.0)], width=0.8, fill="white")
    c.path([(0, 5.95), (0.26, 5.6), (0, 5.0), (-0.26, 5.6)], closed=True, smooth=True, color=None, fill=HEAT_OUT)
    for y, p, words in ((22.4, (0.22, 22.4), "one gas goes in"),
                        (20.9, (1.5, 20.9), "the other gas goes in, more than needed"),
                        (16.4, (3.76, 15.9), "coil that cools what goes out"), (12.4, (6.5, 12.4), "water, 3.7 kg"),
                        (7.6, (0.25, 5.5), "flame, about 5 mm"), (5.2, (1.3, 5.2), "chamber for the flame"),
                        (2.9, (1.2, 1.45), "the water that forms, 3 g")):
        c.segment((10.0, y), p, color="ink", width=0.45)
        c.text((10.0, y), words, pos="right", gap=2)
    c.text((-3.4, TOP - 0.6), "to the drying tube", pos="left", gap=2)
    c.path([(-8.2, 1.6), (-8.2, 1.2), (-3.2, 1.2), (-3.2, 1.6)], width=0.8)
    c.text((-5.7, 1.5), "5 cm", pos="above", gap=2)
