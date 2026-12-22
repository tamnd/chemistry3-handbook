"""F2, Chapter 5, fig:mak-mass-or-volume. One solution made up to a ring, and the same one made on a scale."""

from _f2_05 import DEEP, GOOD, WATER, flask, scale, water_density

from chb.figlib import FULL, figure

SALT_G = 0.150 * 0.250 * 58.44
MASS = SALT_G + (250 - 0.0375 * 16.7) * water_density(20)             # 16.7 mL is the room of one mole of salt in water
assert abs(MASS - 251.1) < 0.05


@figure("f2-05-mass-or-volume", size=(FULL, 2.9), panels=2, kind="apparatus",
        alt="Two ways to one solution. On the left 2.19 grams of salt and water up to the ring of a flask of 250 millilitres. On the right a jug on a scale with 2.19 grams of salt and water, and "
            "the display says 251.1 grams.")
def ways(a, b):
    for c, cap in ((a, "by volume"), (b, "by mass")):
        c.view(-9.5, 9.5, -1.0, 18.5)
        c.caption = cap
    p = flask(a, (0, 0), 250, fill=DEEP)
    m = p.port("mark")[1]
    a.text((1.6, m), "250 mL at 20 °C", pos="right", gap=1, color=GOOD)
    a.text((4.6, 3.2), "2.19 g of salt", pos="right", gap=1)
    top = scale(b, -1.6, 0, "251.1 g", w=10.5, h=2.9, colour=GOOD)
    b.path([(-5.4, top), (2.2, top), (2.4, top + 6.0), (-5.6, top + 6.0)], closed=True, color=None, fill=DEEP)
    b.segment((-5.6, top + 6.0), (2.4, top + 6.0), color=WATER, width=0.8)
    b.path([(-6.2, top + 9.3), (-5.7, top + 8.6), (-5.4, top), (2.2, top), (2.5, top + 9.3)], width=1.1)
    b.path([(2.45, top + 7.8), (4.6, top + 7.4), (4.4, top + 2.6), (2.28, top + 2.0)], width=1.6, smooth=True)
    b.text((5.0, top + 5.2), "2.19 g of salt", pos="right", gap=1, size="footnotesize")
    b.text((-1.6, top + 9.6), "without the jug", pos="above", gap=1, color="muted")
