"""F2, Chapter 6, fig:bat-cube-and-eight-cubes. A cube of 2 cm, and the same content as eight cubes of 1 cm."""

from _f2_06 import COLD, tint

from chb.figlib import FULL, figure

ONE, EIGHT = 6 * 2 ** 2, 8 * 6 * 1 ** 2
assert (ONE, EIGHT, 2 ** 3, 8 * 1 ** 3) == (24, 48, 8, 8)


def cube(c, x, y, s):
    k = 0.42 * s
    c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, fill=tint(COLD, 0.7), width=0.9)
    c.path([(x, y + s), (x + s, y + s), (x + s + k, y + s + k), (x + k, y + s + k)], closed=True, fill=tint(COLD, 0.85), width=0.9)
    c.path([(x + s, y), (x + s + k, y + k), (x + s + k, y + s + k), (x + s, y + s)], closed=True, fill=tint(COLD, 0.5), width=0.9)


@figure("f2-06-cube-and-eight-cubes", size=(FULL, 2.3), panels=2, kind="drawing",
        alt="On the left one cube with an edge of 2 cm. On the right eight cubes with an edge of 1 cm, which have the same content together. The one cube has a surface of 24 square centimetres, the eight have 48.")
def cubes(a, b):
    for c in (a, b):
        c.view(-0.6, 5.6, -0.3, 3.9)
    cube(a, 1.0, 0.2, 2.0)
    a.text((2.0, -0.12), "2 cm", gap=0, size="small")
    for row in (1, 0):
        for i in range(4):
            cube(b, 1.36 * i - 0.2 + 0.0 * row, 0.2 + 1.75 * row, 1.0)
    b.text((0.3, -0.12), "1 cm", gap=0, size="small")
    a.caption, b.caption = f"8 cm³ with {ONE} cm² of skin", f"8 cm³ with {EIGHT} cm² of skin"
