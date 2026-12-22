"""F2, Chapter 9, fig:tlc-sample-of-a-pin. 2 g and 10 micrograms of one solid as cubes, with a pin, in one scale."""

from _f2_09_plate import page, tint

from chb.figlib import WIDE, figure

DENSITY = 1.25                                    # g/cm3: 1 g fills 0.8 cm3
BIG = (2 / DENSITY) ** (1 / 3) * 10               # mm
SMALL = (1e-5 / DENSITY) ** (1 / 3) * 10          # mm
PIN = 2.0                                         # mm, the head
assert round(BIG, 1) == 11.7 and round(SMALL, 2) == 0.20


def cube(c, at, a, colour="#D9DDE2", d=0.35):
    x, y = at
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, fill=colour, width=0.9)
    c.path([(x, y + a), (x + a, y + a), (x + a + d * a, y + a + d * a), (x + d * a, y + a + d * a)], closed=True, fill=tint(colour, 0.55), width=0.9)
    c.path([(x + a, y), (x + a + d * a, y + d * a), (x + a + d * a, y + a + d * a), (x + a, y + a)], closed=True, fill="#B9C0C8", width=0.9)


@figure("f2-09-sample-of-a-pin", size=(WIDE, 2.35), kind="drawing",
        alt="Left: a cube of 2 grams with an edge of 12 millimetres beside a pin with a head of 2 millimetres and a dot. Right, ten times larger: the head of the pin beside a small cube with an edge of 0.2 millimetres.")
def sample_of_a_pin(c):
    page(c, WIDE, 2.35)
    k = 0.2                                       # cm on the page for 1 mm
    y = 1.15
    cube(c, (0.4, y), k * BIG)
    x = 5.0
    c.segment((x, y + 0.1), (x, y + 0.1 + 15 * k), color="#6F7B87", width=1.6)
    c.circle((x, y + 0.1 + 15 * k), k * PIN / 2, fill="#A1381B", width=0.8)
    cube(c, (x + 0.55, y), k * SMALL)
    c.text((0.4 + 0.5 * k * BIG, 0.75), "2 g", gap=0)
    c.text((0.4 + 0.5 * k * BIG, 0.3), "the product", gap=0, size="footnotesize")
    c.text((x + 0.25, 0.75), "a pin, and 10 µg", gap=0)
    c.text((x + 0.25, 0.3), "in the same scale", gap=0, size="footnotesize")
    m, z = (9.0, 3.05), 1.3
    c.circle(m, z, fill="white", color="muted", width=1.0)
    big = 0.6                                     # cm for 1 mm in the lens
    c.circle((m[0] - 0.35, m[1] + 0.1), big * PIN / 2, fill="#A1381B", width=0.8)
    cube(c, (m[0] + 0.72, m[1] - 0.5), big * SMALL)
    for s in (1, -1):
        c.segment((x + 0.62, y + 0.02 + 0.03 * s), (m[0] - 0.6, m[1] + (1.15 if s > 0 else -1.15)), color="muted", width=0.6)
    c.text((9.0, 0.75), "enlarged", gap=0)
    c.text((9.0, 0.3), "head 2 mm, cube 0.2 mm", gap=0, size="footnotesize")
