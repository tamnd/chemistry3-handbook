"""P4, Chapter 4, fig:ste-film. Four pictures of one step, to be read in both directions."""

from _p4_04 import BACK, FORWARD, FULL, mol, page, pt, tint

from chb.figlib import figure

R = 0.34


def pair(c, x, y, a, b, d):
    """Two atoms one above the other, d apart."""
    mol(c, x, y + d / 2, a, R)
    mol(c, x, y - d / 2, b, R)


@figure("p4-04-same-film-backwards", size=(FULL, 1.75), kind="story",
        alt="Four pictures. H2 and I2 fly at each other. They touch. In the third all four atoms lie close, with new pairs of H and I forming. In the fourth two HI fly apart. Over the "
            "pictures an arrow goes to the right, under them an arrow goes to the left.")
def film(c):
    page(c, FULL, 1.75)
    pt.conserved({"H2": 1, "I2": 1}, {"HI": 2})
    for i in range(4):
        x = 0.12 + 3.34 * i
        c.path([(x, 0.75), (x + 3.18, 0.75), (x + 3.18, 3.65), (x, 3.65)], closed=True, width=0.7, color="muted", fill=tint(FORWARD, 0.97), layer=0)
        for k in range(8):
            for y in (0.85, 3.45):
                c.path([(x + 0.12 + 0.39 * k, y), (x + 0.32 + 0.39 * k, y), (x + 0.32 + 0.39 * k, y + 0.1), (x + 0.12 + 0.39 * k, y + 0.1)],
                       closed=True, width=0.3, color="muted")
    m = 2.2
    pair(c, 0.62, m, "H", "H", 0.38)
    pair(c, 2.4, m, "I", "I", 0.54)
    c.arrow((0.95, m), (1.4, m), color="muted", width=0.9)
    c.arrow((2.02, m), (1.6, m), color="muted", width=0.9)
    x = 3.46 + 1.59
    pair(c, x - 0.42, m, "H", "H", 0.42)
    pair(c, x + 0.24, m, "I", "I", 0.62)
    x = 6.8 + 1.59
    pair(c, x - 0.36, m, "H", "H", 0.80)
    pair(c, x + 0.24, m, "I", "I", 0.86)
    x = 10.14 + 1.45
    for s in (1, -1):
        mol(c, x - 0.33, m + 0.62 * s, "H", R)
        mol(c, x + 0.15, m + 0.62 * s, "I", R)
        c.arrow((x + 0.65, m + 0.62 * s), (x + 1.2, m + 0.9 * s), color="muted", width=0.9)
    c.arrow((3.5, 4.1), (9.9, 4.1), color=FORWARD, width=1.6)
    c.text((3.3, 4.1), "forward", pos="left", gap=0, color=FORWARD)
    c.arrow((9.9, 0.32), (3.5, 0.32), color=BACK, width=1.6)
    c.text((10.1, 0.32), "back", pos="right", gap=0, color=BACK)
