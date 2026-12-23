"""Q1, Chapter 6, fig:spi-exchange-is-a-mirror, the still picture of interactive/exchange-is-a-mirror: function, mirror image, comparison."""

from _q1_06 import FULL, INK, KINETIC, page, pair, plane, text

from chb.figlib import figure

H = 3.5


@figure("q1-06-exchange-is-a-mirror", size=(FULL, H), kind="graph",
        alt="Two rows. Above, the plus kind and its mirror image at the diagonal are the same picture: factor plus one. Below, the mirror image of the minus kind has the colours exchanged: factor minus one.")
def mirror(c):
    page(c, FULL, H)
    s = 3.25
    for y, kind, name, words, factor in ((4.75, 1, "plus kind", "the same", "+1"), (0.6, -1, "minus kind", "colours exchanged", "-1")):
        f = pair(kind, 1, 2)
        back = lambda a, b, g=f: g(b, a)
        plane(c, 1.6, y, s, f)
        plane(c, 6.9, y, s, back, words=False)
        c.raw(rf"\node[rotate=90,font=\small] at (0.4,{y + s / 2:.3f}) {{{name}}};")
        c.arrow((5.15, y + s / 2), (6.6, y + s / 2), color=KINETIC, width=1.5)
        text(c, 5.87, y + s / 2, "mirror", INK, "above", gap=4)
        text(c, 11.9, y + s / 2 + 0.55, words, INK)
        c.text((11.9, y + s / 2 - 0.2), rf"$\times\,({factor})$", pos="center", size="large", gap=0)
    text(c, 1.6 + s / 2, 4.75 + s, "the function", INK, "above", gap=4)
    text(c, 6.9 + s / 2, 4.75 + s, "electrons exchanged", INK, "above", gap=4)
