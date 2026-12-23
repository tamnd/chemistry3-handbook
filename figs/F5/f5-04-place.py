"""F5, Chapter 4, opening and Section 1: two pairs of bars, and the way from a number to a place on the page."""

from _f5_04 import CHOSEN, FINE, LOST, PAPER, RAW, READINGS, SECONDS, STRUT, Axes, box, card, fade, lines, marks, oxygen, page, row, tint

from chb.figlib import FILL, FULL, figure
from chb.figlib import chem as ch


@figure("f5-04-opening-two-bars", size=(FULL, 2.2), kind="graph",
        alt="One table with two invented numbers, new 102 and old 100. On the left the two are drawn as bars on an axis that begins at 98, and the first bar is twice as high as the second. On the right the axis begins at 0, and the two bars are almost equally high.")
def opening(c):
    page(c, FULL, 2.2)
    for x0, floor, top, yt in ((1.0, 98, 103, marks(range(98, 103))), (9.5, 0, 125, marks(range(0, 101, 25)))):
        a = Axes(c, (x0, 1.0, x0 + 3.2, 4.7), (0, 2), (floor, top), (), yt, "", "speed, old = 100")
        for x, v, words, colour in ((0.55, 102, "new", CHOSEN), (1.45, 100, "old", RAW)):
            a.bar(x, v, 0.95, colour)
            c.text((a(x, floor)[0], 0.66), STRUT + words, size=FINE)
    card(c, 5.45, 1.75, 8.05, 4.35, fill=PAPER)
    c.text((6.75, 3.95), STRUT + "speed", size=FINE)
    c.segment((5.65, 3.62), (7.85, 3.62), width=0.8)
    for y, words, v in ((3.12, "new", "102"), (2.4, "old", "100")):
        c.text((5.85, y), STRUT + words, pos="right", gap=0)
        c.text((7.65, y), STRUT + v, pos="left", gap=0)
    c.text((6.75, 1.3), STRUT + "invented", size=FINE, color=RAW)


@figure("f5-04-three-views-plot", size=(FULL, 2.2), panels=3, kind="three-views",
        alt="Three views of a dye that fades. What you see: a lamp shines on a cup with a pale blue liquid. What the particles do: 24 molecules of the dye in water, and 12 of them are changed and have no colour any more. "
            "What the symbols say: twelve open rings that fall from 0.21 to 0.08 over 60 seconds.")
def three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    see.polygon([(3.3, 1.7), (6.7, 1.7), (7.3, 5.2), (2.7, 5.2)], fill="white", color="ink", width=1.0, layer=FILL)
    see.polygon([(3.36, 1.8), (6.64, 1.8), (7.08, 4.4), (2.92, 4.4)], fill=tint(CHOSEN, 0.62), color=None, layer=FILL)
    see.polygon([(4.4, 7.9), (5.6, 7.9), (6.1, 6.9), (3.9, 6.9)], fill="#4B5563", color="ink", width=0.8)
    for x0, x1 in ((4.2, 3.6), (5.0, 5.0), (5.8, 6.4)):
        see.segment((x0, 6.6), (x1, 5.5), color=LOST, width=1.4)
    see.text((5, 0.95), STRUT + "the blue gets paler", size=FINE)
    for k in range(24):
        x, y = 1.5 + 1.4 * (k % 6) + 0.25 * ((k // 6) % 2), 7.3 - 1.45 * (k // 6) + 0.22 * ((k * 5) % 3)
        whole = (k * 7) % 24 < 12
        do.circle((x, y), 0.34, color=CHOSEN if whole else RAW, width=1.0, fill=CHOSEN if whole else "white")
    do.text((5, 0.95), STRUT + "12 of 24 are changed", size=FINE)
    a = Axes(symbols, (2.2, 2.3, 9.2, 7.2), (0, 60), (0, 0.25), (), ())
    for v in (0, 30, 60):
        x = a(v, 0)[0]
        symbols.segment((x, 2.3), (x, 2.1), width=0.9)
        symbols.text((x, 1.65), STRUT + str(v), size=FINE)
    for v in (0, 0.1, 0.2):
        y = a(0, v)[1]
        symbols.segment((2.2, y), (2.0, y), width=0.9)
        symbols.text((1.9, y), STRUT + (f"{v:.1f}" if v else "0"), pos="left", gap=0, size=FINE)
    for t, v in zip(SECONDS, READINGS):
        a.dot(t, v, r=0.16, open_=True)
    symbols.text((5.6, 0.85), STRUT + "time in s", size=FINE)
    symbols.text((2.4, 7.75), STRUT + "absorbance", size=FINE, pos="right", gap=0)


@figure("f5-04-number-to-pixel", size=(FULL, 1.75), kind="drawing",
        alt="Two rulers of the same length above each other. The upper one goes from 0 to 60 seconds, the lower one from pixel 60 to pixel 460. The mark for 24 seconds stands above the mark for pixel 220, and both are at 0.4 of the way.")
def number_to_pixel(c):
    page(c, FULL, 1.75)
    x0, x1 = 1.9, 12.7

    def at(share):
        return x0 + share * (x1 - x0)

    box(c, x0, 3.0, x1, 3.55, fill=tint(CHOSEN, 0.88))
    box(c, x0, 1.2, x1, 1.75, fill=tint(RAW, 0.8))
    for t in range(0, 61, 10):
        c.segment((at(t / 60), 3.0), (at(t / 60), 3.25), width=1.0)
        c.text((at(t / 60), 3.86), STRUT + str(t), size=FINE)
    for p in range(60, 461, 50):
        c.segment((at((p - 60) / 400), 1.75), (at((p - 60) / 400), 1.5), width=1.0)
        c.text((at((p - 60) / 400), 0.88), STRUT + str(p), size=FINE)
    c.text((1.6, 3.27), STRUT + "seconds", pos="left", gap=0, size=FINE)
    c.text((1.6, 1.47), STRUT + "pixels", pos="left", gap=0, size=FINE)
    x = at(0.4)
    c.arrow((x, 3.0), (x, 1.75), color=LOST, width=1.8)
    c.text((x - 0.15, 2.38), STRUT + "24 s", pos="left", gap=0, color=LOST)
    c.text((x + 0.15, 2.38), STRUT + "220", pos="right", gap=0, color=LOST)
    c.segment((x0, 0.45), (x, 0.45), color=RAW, width=0.9)
    c.segment((x0, 0.35), (x0, 0.55), color=RAW, width=0.9)
    c.segment((x, 0.35), (x, 0.55), color=RAW, width=0.9)
    c.text((x + 0.2, 0.45), STRUT + "0.4 of the way, on both rulers", pos="right", gap=0, size=FINE)


@figure("f5-04-down-is-more", size=(FULL, 2.45), kind="drawing",
        alt="A sheet of 480 by 370 pixels with an axis on its left. On the outside the pixels are counted from 0 at the top to 370 at the bottom. On the axis the absorbance goes from 0 at the bottom, pixel 320, up to 0.25, pixel 20. The point 0.15 stands at pixel 140.")
def down_is_more(c):
    page(c, FULL, 2.45)
    s, left, top = 0.0148, 3.3, 5.95

    def at(px, py):
        return left + s * px, top - s * py

    (x0, y0), (x1, y1) = at(0, 370), at(480, 0)
    box(c, x0, y0, x1, y1, color="muted")
    c.path([at(60, 20), at(60, 320), at(460, 320)], width=1.1)
    for v, p in ((0, 320), (0.05, 260), (0.10, 200), (0.15, 140), (0.20, 80), (0.25, 20)):
        c.segment(at(60, p), at(54, p), width=0.9)
        c.text(at(50, p), STRUT + f"{v:.2f}", pos="left", gap=0, size=FINE)
    c.segment(at(60, 140), at(220, 140), color=CHOSEN, width=0.9, dash="dashed")
    c.circle(at(220, 140), 0.09, color=CHOSEN, width=1.3, fill="white")
    c.arrow((2.35, y1), (2.35, y0), color=LOST, width=1.6)
    for p in (0, 140, 370):
        y = at(0, p)[1]
        c.segment((2.25, y), (2.45, y), color=LOST, width=1.0)
        c.text((2.15, y), STRUT + str(p), pos="left", gap=0, size=FINE, color=LOST)
    lines(c, 0.1, 3.05, ["pixels", "grow", "downwards"], size=FINE, color=LOST, step=0.4)
    c.arrow((10.85, at(0, 320)[1]), (10.85, at(0, 20)[1]), color=CHOSEN, width=1.6)
    lines(c, 11.05, 3.9, ["the numbers", "grow", "upwards"], size=FINE, color=CHOSEN, step=0.4)
    c.text((at(230, 140)[0] + 0.1, at(0, 140)[1]), STRUT + "0.15 is pixel 140", pos="right", gap=0, size=FINE)


@figure("f5-04-plot-in-text", size=(FULL, 2.5), kind="drawing",
        alt="A sheet with twelve lines of text. Each line begins with a time from 5 to 60 seconds and a stroke. A star stands farther to the right when the absorbance is larger, so the stars run from the upper right to the lower left.")
def plot_in_text(c):
    page(c, FULL, 2.5)
    box(c, 0.6, 0.35, 12.6, 5.85, fill=PAPER, color="muted", width=0.7)
    for k, (t, v) in enumerate(zip(SECONDS, READINGS)):
        y = 5.55 - 0.44 * k
        place = round(v / 0.25 * 50)
        row(c, 0.9, y, f"{t:2d} s |", color=RAW, size=FINE)
        row(c, 0.9, y, " " * (6 + place) + "*", color=CHOSEN)


def window_box(c, box_, lo, hi, step):
    a = Axes(c, box_, (0, 60), (lo, hi), marks(range(0, 61, 20)), marks([k * step for k in range(round(hi / step) + 1) if k * step >= lo], 2), "time in s", "absorbance")
    a.line([(t, fade(t)) for t in range(5, 61)])
    return a


@figure("f5-04-stretch-the-window", size=(FULL, 2.25), kind="graph",
        alt="One curve, the fading of a dye from 0.20 to 0.08 in 5 to 60 seconds, in a window from 0 to 0.25. The curve falls over about half of the height.")
def stretch(c):
    page(c, FULL, 2.25)
    window_box(c, (3.0, 1.15, 10.6, 5.1), 0, 0.25, 0.05)


@figure("f5-04-bank-to-45", size=(FULL, 2.35), kind="graph",
        alt="The oxygen in the air at Mauna Loa, 35 yearly means from 1991 to 2025, in three frames with the same window. In a low and wide frame the points fall slowly, in a square frame they fall at about 45 degrees, and in a high and narrow frame they seem to fall off a cliff.")
def bank(c):
    page(c, FULL, 2.35)
    data = oxygen()
    for box_ in ((1.2, 2.3, 5.6, 3.6), (7.1, 1.3, 10.2, 4.7), (11.7, 1.3, 12.7, 4.7)):
        wide = box_[2] - box_[0] > 2
        a = Axes(c, box_, (1990, 2026), (-900, 0), [(v, str(v)) for v in ((1990, 2020) if wide else (2010,))], marks((-800, -400, 0)), "year")
        for year, _, v in data:
            a.dot(year, v, r=0.035)
    c.text((1.35, 5.5), STRUT + "change of O\\textsubscript{2}/N\\textsubscript{2} at Mauna Loa, in per meg", pos="right", gap=0, size=FINE)


@figure("f5-04-check-pixel", size=(FULL, 2.4), kind="graph",
        alt="A plot on a sheet of 480 by 370 pixels. The time goes from 0 to 80 minutes between the pixels 60 and 460, the concentration from 0 to 3 millimole per litre between the pixels 320 and 20. One open ring stands at pixel 310 along x and pixel 120 along y.")
def check_pixel(c):
    page(c, FULL, 2.4)
    s, left, top = 0.0145, 3.1, 5.8

    def at(px, py):
        return left + s * px, top - s * py

    c.path([at(60, 20), at(60, 320), at(460, 320)], width=1.1)
    for px, words in ((60, "0"), (460, "80 min")):
        c.segment(at(px, 320), at(px, 327), width=0.9)
        c.text((at(px, 0)[0], at(0, 344)[1]), STRUT + words, size=FINE)
        c.text((at(px, 0)[0], at(0, 372)[1]), STRUT + f"pixel {px}", size=FINE, color=LOST)
    for py, words in ((320, "0"), (20, "3 mmol/L")):
        c.segment(at(60, py), at(53, py), width=0.9)
        c.text(at(48, py), STRUT + words, pos="left", gap=0, size=FINE)
        c.text((1.55, at(0, py)[1]), STRUT + f"pixel {py}", pos="left", gap=0, size=FINE, color=LOST)
    c.circle(at(310, 120), 0.1, color=CHOSEN, width=1.4, fill="white")
    for p, q in ((at(310, 128), at(310, 320)), (at(302, 120), at(60, 120))):
        c.segment(p, q, color=RAW, width=0.8, dash="dashed")
    c.text(at(322, 120), STRUT + "pixel 310 along x, 120 along y", pos="right", gap=0, size=FINE, color=LOST)
