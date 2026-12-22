"""S13, Chapter 1, fig:ray-four-tests. A table of the four tests and what light and a minus charge would do in each."""

from _s13_01 import (
    ELECTRON,
    FULL,
    GLOW,
    IRON,
    bend,
    electron,
    figure,
    page,
    plate,
    proton,
    tint,
)

ROWS = (("shadow", "a cross gives a sharp shadow", True, True), ("plates", "the ray goes to the plus plate", False, True),
        ("magnet", "the ray bends", False, True), ("cup", "a metal cup gets a minus charge", False, True))


def mark(c, x, y, yes):
    if yes:
        c.path([(x - 0.17, y), (x - 0.05, y - 0.15), (x + 0.2, y + 0.18)], color=GLOW, width=1.8)
    else:
        for s in (1, -1):
            c.segment((x - 0.15, y - 0.15 * s), (x + 0.15, y + 0.15 * s), color="ink", width=1.4)


@figure("s13-01-four-tests", size=(FULL, 2.15), kind="drawing",
        alt="A table with four rows. Shadow: the cross gives a sharp shadow; light can do this, a minus charge can do this. Plates: the "
            "ray goes to the plus plate; light cannot, a minus charge can. Magnet: the ray bends; light cannot, a minus charge can. "
            "Cup: a metal cup gets a minus charge; light cannot, a minus charge can.")
def tests(c):
    page(c, FULL, 2.15)
    top = 4.95
    for x, words in ((2.0, "test"), (4.0, "what was seen"), (9.75, "light?"), (12.0, "minus charge?")):
        c.text((x, top), words, pos="center" if x > 9 else "right" if x > 3 else "left", gap=0, color="mutedtext")
    for k, (name, seen, light, minus) in enumerate(ROWS):
        y = 4.1 - 1.05 * k
        c.segment((0.2, y + 0.53), (13.2, y + 0.53), color="light", width=0.7)
        c.text((2.0, y), name, pos="left", gap=0)
        x = 2.95
        if k == 0:
            c.circle((x, y), 0.36, color=None, fill=tint(GLOW, 0.45))
            for a, b in ((0.05, 0.24), (0.24, 0.05)):
                c.rounded_rect(x - a, y - b, x + a, y + b, 0.01, color="ink", width=0.4, fill="ink")
        elif k == 1:
            plate(c, x - 0.45, x + 0.45, y + 0.26, 0.1)
            plate(c, x - 0.45, x + 0.45, y - 0.36, 0.1)
            proton(c, x + 0.62, y + 0.31, 0.1)
            c.path(bend(x - 0.45, x + 0.3, y - 0.08, 0.45, x + 0.45), color=ELECTRON, width=1.3)
        elif k == 2:
            c.path([(x - 0.4, y + 0.38), (x - 0.4, y + 0.12), (x + 0.4, y + 0.12), (x + 0.4, y + 0.38), (x + 0.18, y + 0.38), (x + 0.18, y + 0.28),
                    (x - 0.18, y + 0.28), (x - 0.18, y + 0.38)], closed=True, color="ink", width=0.5, fill=tint(IRON, 0.5))
            c.path(bend(x - 0.45, x + 0.3, y - 0.08, -0.45, x + 0.5), color=ELECTRON, width=1.3)
        else:
            c.path([(x - 0.1, y + 0.3), (x + 0.42, y + 0.3), (x + 0.42, y - 0.3), (x - 0.1, y - 0.3)], color="ink", width=1.4)
            c.segment((x - 0.5, y), (x + 0.12, y), color=ELECTRON, width=1.3)
            electron(c, x + 0.2, y, 0.11)
        c.text((4.0, y), seen, pos="right", gap=0)
        mark(c, 9.75, y, light)
        mark(c, 12.0, y, minus)
