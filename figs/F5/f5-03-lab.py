"""F5, Chapter 3, Section 6 and the last problem: ten glasses, a square of pixels, a camera that helps, and two files of one solution."""

from _f5_03 import (BAD, CHOSEN, FINE, LOST, PAPER, RAW, STRUT, Plot, cup, page, tint)

from chb.figlib import FILL, FULL, figure

DROPS = range(1, 11)


def encode(x):
    """The number of a pixel, 0 to 255, for a share x of the most light: the rule of sRGB."""
    return 255 * (12.92 * x if x <= 0.0031308 else 1.055 * x ** (1 / 2.4) - 0.055)


def red(n, share):
    """The red number of glass n when the camera takes the share of the way to a steady mean. The glass fills three quarters."""
    def light(k):
        return 0.80 * 10 ** (-0.06 * k)

    def mean(k):
        return 0.25 * 0.80 + 0.75 * light(k)
    return encode(min(1, light(n) * (mean(1) / mean(n)) ** share))


FIXED = [round(red(n, 0)) for n in DROPS]
HELPED = [round(red(n, 1)) for n in DROPS]
assert FIXED == [217, 204, 192, 181, 170, 160, 150, 141, 132, 124] and HELPED == [217, 214, 209, 205, 200, 195, 190, 184, 178, 172]


def water(n):
    """The blue of glass n: red falls most, green less, blue least."""
    return "#" + "".join(f"{round(encode(0.80 * 10 ** (-k * n))):02X}" for k in (0.06, 0.028, 0.006))


@figure("f5-03-lab-ten-glasses", size=(FULL, 2.7), kind="drawing",
        alt="Two views of the table. From the front: ten clear cups in one row on a tray, numbered 1 to 10, with water at the same height that is pale blue in cup 1 and dark blue in cup 10, and a white paper behind them. "
            "From the side: the window, a white paper that stands upright, a cup on the tray, and the phone on a pile of books at the height of the water.")
def ten_glasses(c):
    page(c, FULL, 2.7)
    c.text((0.1, 6.45), STRUT + "from the front", pos="right", gap=0)
    c.polygon([(0.45, 1.35), (8.35, 1.35), (8.35, 5.95), (0.45, 5.95)], fill="#FFFFFF", color="muted", width=0.9, layer=FILL)
    c.text((4.4, 5.55), STRUT + "white paper", size=FINE, color=RAW)
    c.polygon([(0.1, 1.0), (8.7, 1.0), (8.85, 1.35), (-0.0, 1.35)], fill=tint(RAW, 0.75), color="ink", width=0.9, layer=FILL)
    for n in DROPS:
        x = 0.86 + 0.786 * (n - 1)
        cup(c, x, 1.4, 0.68, 2.3, 2 / 3, water(n))
        c.text((x, 4.05), str(n), size=FINE)
    c.text((0.1, 0.5), STRUT + "one drop", pos="right", gap=0, size=FINE)
    c.arrow((1.75, 0.5), (7.0, 0.5), color="muted", width=1.1)
    c.text((8.7, 0.5), STRUT + "ten drops", pos="left", gap=0, size=FINE)

    c.text((9.35, 6.45), STRUT + "from the side", pos="right", gap=0)
    c.segment((9.2, 0.95), (13.4, 0.95), color="ink", width=1.4)
    c.polygon([(9.35, 1.0), (11.35, 1.0), (11.35, 1.2), (9.35, 1.2)], fill=tint(RAW, 0.75), color="ink", width=0.9, layer=FILL)
    c.segment((9.65, 1.2), (9.65, 5.1), color="ink", width=2.2)
    c.text((9.5, 5.45), STRUT + "paper", size=FINE, pos="right", gap=0)
    cup(c, 10.55, 1.25, 0.8, 2.3, 2 / 3, water(4))
    for k, colour in enumerate(("#C9B79A", "#A9B7C6", "#D8C7B0", "#B9C4A6")):
        c.polygon([(12.0, 0.98 + 0.27 * k), (13.35, 0.98 + 0.27 * k), (13.35, 1.25 + 0.27 * k), (12.0, 1.25 + 0.27 * k)], fill=colour, color="ink", width=0.8, layer=FILL)
    c.polygon([(12.25, 2.08), (12.43, 2.08), (12.43, 3.45), (12.25, 3.45)], fill="#374151", color="ink", width=0.9, layer=FILL)
    c.text((12.35, 3.75), STRUT + "phone", size=FINE)
    c.segment((12.2, 2.25), (11.0, 2.25), color=CHOSEN, width=1.0, dash="dashed")
    c.text((12.7, 0.5), STRUT + "books", size=FINE)
    c.text((13.4, 5.85), STRUT + "light of the day", size=FINE, pos="left", gap=0)
    for y in (5.3, 4.85):
        c.arrow((13.0, y), (11.9, y - 0.55), color=LOST, width=1.2)


@figure("f5-03-lab-square-of-pixels", size=(FULL, 2.0), kind="drawing",
        alt="Three pictures: all ten glasses, glass 1 by itself and glass 10 by itself. In each a small square lies at the same height in the middle of the water. The square of glass 1 is drawn large on the right, with the red numbers of five points: 216, 218, 217, 219 and 215, and their mean, 217.")
def square_of_pixels(c):
    page(c, FULL, 2.0)

    def square(x, y, r):
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color=BAD, width=1.5)

    def picture(x0, x1, name):
        c.polygon([(x0, 0.75), (x1, 0.75), (x1, 4.45), (x0, 4.45)], fill=PAPER, color="ink", width=1.1, layer=FILL)
        c.text(((x0 + x1) / 2, 0.38), STRUT + name, size=FINE)

    picture(0.1, 4.7, "all in one picture")
    for n in DROPS:
        x = 0.42 + 0.44 * (n - 1)
        cup(c, x, 1.5, 0.39, 1.7, 2 / 3, water(n), width=0.8)
        square(x, 2.07, 0.075)
    for x0, n in ((4.95, 1), (7.4, 10)):
        picture(x0, x0 + 2.2, f"glass {n} by itself")
        cup(c, x0 + 1.1, 1.0, 1.9, 3.1, 2 / 3, water(n), width=1.1)
        square(x0 + 1.1, 2.07, 0.17)
    x0, y0, w = 10.2, 1.05, 3.1
    c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)], fill=water(1), color=BAD, width=1.6, layer=FILL)
    points = ((0.55, 2.55, 216), (2.45, 2.45, 218), (1.55, 1.6, 217), (0.65, 0.7, 219), (2.5, 0.6, 215))
    assert sum(p[2] for p in points) / 5 == 217 == FIXED[0]
    for x, y, value in points:
        c.point((x0 + x, y0 + y), color="ink", r=1.3)
        c.text((x0 + x, y0 + y - 0.33), str(value), size=FINE)
    c.text((x0 + w / 2, 4.6), STRUT + "glass 1, large", size=FINE)
    c.text((x0 + w / 2, 0.55), STRUT + "mean of red: 217", color=BAD)


@figure("f5-03-lab-camera-that-helps", size=(FULL, 2.45), kind="graph",
        alt="The red number of the ten glasses, computed. In one picture it falls from 217 to 124 along a full line. In single pictures, with a camera that keeps the mean of each picture steady, it falls only from 217 to 172 along a dashed line.")
def camera(c):
    page(c, FULL, 2.45)
    p = Plot(c, (1.2, 1.2, 9.2, 5.5), (0.5, 10.5), (110, 230))
    p.axes(tuple(DROPS), (120, 140, 160, 180, 200, 220), "number of the glass, and of its drops", "red number of a pixel", grid=True)
    fine = [1 + k / 10 for k in range(91)]
    p.line([(x, red(x, 0)) for x in fine], color=CHOSEN, width=1.8)
    p.line([(x, red(x, 1)) for x in fine], color=LOST, width=1.8, dash="dashed")
    for values, share, colour, name, note in ((HELPED, 1, LOST, "single pictures", "the camera helps"), (FIXED, 0, CHOSEN, "all in one picture", "one choice for all")):
        _, v = p.at(10, red(10, share))
        c.text((9.45, v + 0.24), STRUT + name, pos="right", gap=0, color=colour)
        c.text((9.45, v - 0.24), STRUT + f"{values[0]} to {values[-1]}, {note}", pos="right", gap=0, size=FINE)
    c.text((9.45, 5.3), STRUT + "computed", pos="right", gap=0, size=FINE, color=RAW)


@figure("f5-03-problem-two-files", size=(4.8, 2.3), kind="graph",
        alt="Invented absorbances of one solution from two files, from 500 to 580 nanometres. File A, rings: 0.120, 0.310, 0.460, 0.380, 0.150. File B, squares: 0.080, 0.175, 0.250, 0.210, 0.095. Both are largest at 540.")
def two_files(c):
    page(c, 4.8, 2.3)
    nm, a, b = (500, 520, 540, 560, 580), (0.120, 0.310, 0.460, 0.380, 0.150), (0.080, 0.175, 0.250, 0.210, 0.095)
    p = Plot(c, (1.3, 1.2, 9.8, 5.1), (490, 590), (0, 0.5))
    p.axes(nm, (0, 0.1, 0.2, 0.3, 0.4, 0.5), "wavelength in nm", "absorbance", fy=lambda y: f"{y:.1f}", grid=True)
    p.dots(zip(nm, a, strict=True), r=2.4, color=CHOSEN, hollow=True)
    for x, y in zip(nm, b, strict=True):
        u, v = p.at(x, y)
        c.polygon([(u - 0.09, v - 0.09), (u + 0.09, v - 0.09), (u + 0.09, v + 0.09), (u - 0.09, v + 0.09)], fill="white", color=LOST, width=1.3)
    u, v = p.at(540, 0.46)
    c.text((u + 0.25, v + 0.1), STRUT + "file A", pos="right", gap=0, color=CHOSEN)
    u, v = p.at(540, 0.25)
    c.text((u + 0.25, v + 0.12), STRUT + "file B", pos="right", gap=0, color=LOST)
    c.text((11.9, 4.9), STRUT + "invented", pos="left", gap=0, size=FINE, color=RAW)
