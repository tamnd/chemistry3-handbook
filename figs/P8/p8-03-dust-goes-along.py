from _p8_03 import GLASS, GRAIN, GREY, MARK, STRUT, WAX, body, cap, cos, floor, foot, ground, page, posts, sin, tint

from chb.figlib import FULL, figure

COLOURS = "real"


def grain(c, x, y, r=0.17):
    pts = [(x + r * m * cos(a), y + r * m * sin(a)) for a, m in ((10, 1.1), (75, 0.9), (130, 1.15), (185, 0.95), (240, 1.1), (300, 1.0))]
    c.path(pts, closed=True, color="ink", width=0.7, fill=tint(GRAIN, 0.15), layer=MARK)


@figure("p8-03-dust-goes-along", size=(FULL, 2.05), kind="drawing",
        alt="Left, a flat drop glides to the right over a smooth floor. Grains of dirt lie behind it as before. Right, a drop that is nearly "
            "a ball rolls to the right over a floor with fine hills. Grains lie on the tops in front of it, and behind it the floor is "
            "clean. Grains sit on the skin of the ball.")
def dust(c):
    page(c, FULL, 2.05)
    y = 1.25
    floor(c, 0.2, 6.2, y, GLASS, 0.35)
    v = 2.9
    body(c, cap(3.7, y, foot(v, 70), 70), width=1.4)
    for x in (0.75, 1.3, 1.85, 5.65):
        grain(c, x, y + 0.17)
    grain(c, 3.4, y + 0.17)
    c.arrow((3.1, 3.2), (4.6, 3.2), color=GREY, width=1.4)
    c.text((3.85, 3.55), STRUT + "glides", color=GREY)
    c.text((1.3, y + 0.75), STRUT + "stays")
    c.text((3.2, 0.4), STRUT + "smooth floor")
    x0, x1 = 7.2, 13.2
    ground(c, [(x0, y - 0.3), *posts(x0 + 0.22, 0.3, y, 0.3, 19, 0.15), (x1, y - 0.3)], y - 0.6, WAX, "#7A5410", 0.6, width=0.9)
    w = foot(v, 158)
    body(c, cap(10.2, y, w, 158), width=1.4)
    r = w / (2 * sin(158))
    m = y - r * cos(158)
    for a in (150, 60, 245, 20):
        grain(c, 10.2 + (r - 0.02) * cos(a), m + (r - 0.02) * sin(a), 0.15)
    for x in (11.9, 12.55):
        grain(c, x, y + 0.17)
    c.text((8.0, y + 0.45), STRUT + "clean")
    big = r + 0.45
    pts = [(10.2 + big * cos(a), m + big * sin(a)) for a in range(125, 54, -3)]
    c.polyline(pts, color=GREY, width=1.4)
    c.arrow(pts[-2], (10.2 + big * cos(48), m + big * sin(48)), color=GREY, width=1.4)
    c.text((12.35, m + big * 0.75 + 0.15), STRUT + "rolls", color=GREY)
    c.text((10.2, 0.25), STRUT + "leaf with hills of wax")
