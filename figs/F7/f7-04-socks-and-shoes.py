"""F7, Chapter 4, fig:mtb-socks. Two acts on a foot, in two orders."""

from _f7 import page
from _f7_01 import DARK

from chb.figlib import WIDE, figure

FOOT = [(-0.3, 1.25), (-0.3, 0.25), (-0.36, 0.0), (0.75, 0.0), (0.82, 0.16), (0.62, 0.34), (0.18, 0.5), (0.14, 1.25)]
SOCK, SHOE = "#F6D776", "#8C5A2B"


def bigger(d, top=1.25):
    x0, y0 = 0.1, 0.35
    out = []
    for x, y in FOOT:
        a = x + (d if x > x0 else -d)
        b = y + (d if y > y0 and y < 1.2 else -d if y < 0.2 else 0)
        out.append((a, min(b, top)))
    return out


def draw(c, at, layers):
    def put(pts, **kw):
        c.path([(at[0] + x, at[1] + y) for x, y in pts], closed=True, **kw)

    put(FOOT, color=DARK, fill="#F3DCC8", width=1.0)
    for k, what in enumerate(layers):
        d = 0.07 + 0.11 * k
        if what == "sock":
            put(bigger(d, 1.02), color=DARK, fill=SOCK, width=1.0)
        else:
            put(bigger(d, 0.62), color=DARK, fill=SHOE, width=1.0)
            put([(-0.42 - d, -d - 0.12), (0.88 + d, -d - 0.12), (0.88 + d, -d), (-0.42 - d, -d)], color=DARK, fill=DARK, width=0.6)


@figure("f7-04-socks-and-shoes", size=(WIDE, 1.95), kind="drawing",
        alt="Two rows with three pictures of one foot. Above: a bare foot, then a yellow sock on it, then a brown shoe over the sock. Below: a bare foot, then a brown shoe on it, then a yellow sock that covers the shoe.")
def socks(c):
    page(c, WIDE, 1.95)
    for y, first, second in ((2.85, "sock", "shoe"), (0.5, "shoe", "sock")):
        for k, layers in enumerate(((), (first,), (first, second))):
            draw(c, (1.4 + 3.7 * k, y), layers)
        for k, word in enumerate((first, second)):
            c.arrow((2.75 + 3.7 * k, y + 0.45), (4.05 + 3.7 * k, y + 0.45), width=1.1)
            c.text((3.4 + 3.7 * k, y + 0.78), word, size="small", tick=True)
