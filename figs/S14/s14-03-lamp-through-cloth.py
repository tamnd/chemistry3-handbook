"""S14, Chapter 3, fig:brg-lamp-through-cloth. A street lamp with the bare eye and through fine cloth. A drawing with drawn places."""

from _s14_03 import DARK, STRUT, colour, dark, page, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def house(c, x0):
    """A street at night with the pole of the lamp."""
    c.path([(x0, 0.75), (x0 + 6.4, 0.75), (x0 + 6.4, 1.5), (x0, 1.5)], closed=True, color=None, fill="#2F3540")
    for a, w, h in ((0.2, 1.3, 1.5), (4.6, 1.6, 1.9)):
        c.path([(x0 + a, 1.5), (x0 + a + w, 1.5), (x0 + a + w, 1.5 + h), (x0 + a, 1.5 + h)], closed=True, color=None, fill="#141820")
        for i in range(2):
            c.path([(x0 + a + 0.25 + 0.55 * i, 2.3), (x0 + a + 0.5 + 0.55 * i, 2.3), (x0 + a + 0.5 + 0.55 * i, 2.65), (x0 + a + 0.25 + 0.55 * i, 2.65)], closed=True, color=None, fill="#6B5B2E")
    c.segment((x0 + 3.2, 1.3), (x0 + 3.2, 4.15), color="#5B6472", width=2.6)


def light(c, x, y, r):
    c.circle((x, y), 2.1 * r, color=None, fill=tint("#FDE68A", 0.0) if r < 0.1 else "#4A4632")
    c.circle((x, y), r, color=None, fill="#FFF7D6")


@figure("s14-03-lamp-through-cloth", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures of the same street at night. On the left one lamp on a pole shines as one point. On the right, through cloth, the lamp stands in the middle of a cross of smaller lamps, up, down, left and right. Each small lamp is a short strip of colour, blue toward the middle and red outside.")
def lamp_through_cloth(c):
    page(c, FULL, 2.6)
    for x0, words in ((0.2, "with the bare eye"), (6.86, "through fine cloth")):
        dark(c, x0, 0.75, x0 + 6.4, 6.45)
        house(c, x0)
        c.text((x0 + 3.2, 0.32), STRUT + words)
    y = 4.35
    light(c, 3.4, y, 0.16)
    x = 10.06
    c.path([(x - 2.9, y), (x + 2.9, y)], color=DARK, width=0.1)
    for n in (1, 2, 3):
        for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for i in range(19):
                nm = 460 + 10 * i
                far = 0.6 * n * nm / 560
                if v < 0 and far > 1.9:
                    continue
                w = 0.105 - 0.02 * n
                p = (x + u * far, y + v * far)
                c.path([(p[0] - w * abs(v) - 0.022 * n * abs(u), p[1] - w * abs(u) - 0.022 * n * abs(v)), (p[0] + w * abs(v) + 0.022 * n * abs(u), p[1] - w * abs(u) - 0.022 * n * abs(v)),
                        (p[0] + w * abs(v) + 0.022 * n * abs(u), p[1] + w * abs(u) + 0.022 * n * abs(v)), (p[0] - w * abs(v) - 0.022 * n * abs(u), p[1] + w * abs(u) + 0.022 * n * abs(v))],
                       closed=True, color=None, fill=tint(colour(nm), 0.12 * (n - 1)))
    light(c, x, y, 0.16)
