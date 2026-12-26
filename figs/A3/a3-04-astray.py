"""A3, Chapter 4, Section 4: five ways of stray light, the roof of the absorbance, the second order on the first, and a dark cup."""

from _a3_04 import (
    ANALYTE,
    CARD,
    DISTURB,
    FILL,
    FULL,
    GREY,
    INK,
    PART,
    RIGHT,
    WRONG,
    Plot,
    angle,
    band,
    camera,
    cross,
    figure,
    film,
    lamp,
    math,
    model,
    np,
    page,
    rect,
    shown,
    tint,
    visible,
    way,
    words,
)

RED = "#C81E1E"                           # red water


def number(c, x, y, n):
    c.circle((x, y), 0.24, fill="white", color=WRONG, width=1.2)
    words(c, x, y - 0.01, f"{n}", WRONG)


@figure("a3-04-where-stray-light-comes-from", size=(FULL, 2.75), kind="apparatus",
        alt="The box from the side with its lid a little open, a cup of red water before the slit, the film and the camera. Five broken lines with numbers show light that lost its way. 1 comes in under the lid. 2 goes over the cup. 3 is thrown back by the wall inside the box. 4 is spread by a scratch on the film. 5 is spread by the edge of the slit.")
def five_ways(c):
    page(c, FULL, 2.75)
    x0, x1, y0, y1, y = 4.6, 11.4, 1.0, 5.2, 2.7
    lamp(c, 0.75, y + 0.5)
    c.segment((1.45, 1.6), (1.45, 4.8), color=GREY, width=2.0)
    words(c, 0.55, 1.0, "lamp and paper", pos="right")
    c.path([(x0, y - 0.12), (x0, y0), (x1, y0), (x1, y1 - 0.05)], color=CARD, width=3.0)
    c.segment((x0, y + 0.12), (x0, y1), color=CARD, width=3.0)
    c.segment((x0 - 0.1, y1 + 0.42), (x1 + 0.15, y1 + 0.05), color=CARD, width=3.0)
    words(c, 9.8, y1 + 0.55, "lid", CARD)
    film(c, x1, y - 0.55, y + 0.55, 4.5)
    camera(c, x1 + 0.2, y, 1.7, 0.34)
    c.polygon([(3.2, 1.75), (4.05, 1.75), (4.15, 3.35), (3.1, 3.35)], fill=tint(RED, 0.45), color=None, layer=FILL)
    c.path([(3.1, 3.6), (3.2, 1.75), (4.05, 1.75), (4.15, 3.6)], color=INK, width=1.0)
    words(c, 3.62, 1.35, "cup")
    c.arrow((1.6, y), (3.1, y), color=PART["source"], width=1.8)
    c.arrow((4.15, y), (x1 - 0.1, y), color=RED, width=1.8)
    stray = {"dash": "dashed", "color": WRONG, "width": 1.1}
    c.path([(2.9, 5.75), (x0 + 0.05, y1 + 0.16), (x1 - 0.1, y + 0.45)], arrow="->", **stray)
    number(c, 2.68, 5.8, 1)
    c.path([(1.6, 4.0), (4.0, 4.25), (x0, y + 0.06), (x1 - 0.1, y - 0.2)], arrow="->", **stray)
    number(c, 3.95, 4.6, 2)
    c.path([(x0 + 0.1, y - 0.05), (7.6, y0 + 0.08), (x1 - 0.1, y - 0.42)], arrow="->", **stray)
    number(c, 7.6, y0 - 0.32, 3)
    for v in (0.75, 0.42, -0.6):
        c.segment((x1 + 0.02, y + 0.25), (x1 + 0.2 + 0.75, y + 0.25 + v), **stray)
    number(c, 12.65, y + 1.35, 4)
    c.path([(x0 + 0.05, y + 0.12), (5.6, y1 - 1.1)], arrow="->", **stray)
    number(c, 5.82, y1 - 0.92, 5)
    words(c, 12.35, 1.0, "camera", PART["detector"])
    words(c, x1 - 0.2, y + 1.0, "film", PART["selector"], pos="left")


@figure("a3-04-roof-of-the-absorbance", size=(FULL, 2.9), kind="graph",
        alt="The absorbance shown against the true absorbance from 0 to 4. A thin straight line shows an instrument without stray light. With 0.1 percent of stray light the curve bends near 2 and stays under 3. With 1 percent it bends near 1 and stays under 2. With 5 percent it stays under 1.3.")
def roof(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.2, 1.25, 9.9, 6.4), (0, 4), (0, 3.4))
    p.axes(range(5), range(4), "true absorbance", "absorbance shown")
    a = np.linspace(0, 4, 160)
    p.points((0, 3.4), (0, 3.4), GREY, 0.9, dash="dashed")
    for s, top, ink, name in ((0.001, 3.0, RIGHT, "0.1 percent"), (0.01, 2.0, ANALYTE, "1 percent"), (0.05, 1.3, DISTURB, "5 percent")):
        assert round(-math.log10(s), 1) == top
        p.points(a, shown(a, s), ink, 2.2)
        p.level(-math.log10(s), 2.2, 4, ink, 0.8, "dotted")
        words(c, 10.1, p.v(top) + 0.03, f"{name}: roof {top:g}", ink, pos="right")
    words(c, 10.1, 6.35, "stray light", GREY, pos="right")
    p.text(2.35, 2.85, "none", GREY, pos="left")


@figure("a3-04-second-order-on-first", size=(FULL, 3.0), kind="drawing",
        alt="Two drawings of light that falls on a film. Above: infrared light of 800 nanometres leaves at 23.6 degrees in its first order, and blue light of 400 nanometres leaves in the same direction in its second order. Below: an orange filter stands before the film, the blue light ends at it, and only the light of 800 nanometres leaves at 23.6 degrees.")
def guest(c):
    page(c, FULL, 3.0)
    t, blue = angle(800), visible(400)
    assert round(t, 1) == round(angle(400, 2), 1) == 23.6
    for y, clean in ((4.6, False), (0.9, True)):
        x = 4.6
        film(c, x, y - 0.35, y + 2.5, 3.5)
        c.arrow((0.5, y + 0.12), (x - 0.12, y + 0.12), color=INK, width=1.8)
        if clean:
            rect(c, 2.6, y - 0.4, 2.9, y + 0.75, tint("#EA580C", 0.35), "#EA580C", 1.0)
            c.arrow((0.5, y - 0.12), (2.55, y - 0.12), color=blue, width=1.8)
            cross(c, 2.75, y - 0.12, 0.13)
            words(c, 2.75, y + 1.05, "orange filter", "#C2410C")
        else:
            c.arrow((0.5, y - 0.12), (x - 0.12, y - 0.12), color=blue, width=1.8)
        words(c, 0.5, y + 0.5, "800 nm", pos="right")
        words(c, 0.5, y - 0.5, "400 nm", blue, pos="right")
        p = (x + 0.05, y)
        n = way((0, 0), t + 90, 0.07)
        c.arrow((p[0] + n[0], p[1] + n[1]), way((p[0] + n[0], p[1] + n[1]), t, 4.6), color=INK, width=1.8)
        if not clean:
            c.arrow((p[0] - n[0], p[1] - n[1]), way((p[0] - n[0], p[1] - n[1]), t, 4.6), color=blue, width=1.8)
        c.segment(p, (p[0] + 4.3, y), color=GREY, width=0.7, dash="dashed")
        c.arc(p, 2.4, 0, t, color=GREY, width=0.8)
        words(c, p[0] + 2.75, y + 0.52, "23.6°", GREY, pos="right")
        q = way(p, t, 4.75)
        words(c, q[0] + 0.1, q[1] + 0.22, "800 nm, order 1", pos="right")
        words(c, q[0] + 0.1, q[1] - 0.24, "no guest" if clean else "400 nm, order 2", RIGHT if clean else blue, pos="right")


@figure("a3-04-test-with-a-dark-cup", size=(FULL, 2.6), kind="apparatus",
        alt="Two rows. Above, light goes through a cup of clear water, and the bar for the light at one place of the scale is full, 100 percent. Below, a cup with dark red water stops all the green light, and the bar is still 2 percent long. This is stray light.")
def dark(c):
    page(c, FULL, 2.6)
    for y, ink, said, share in ((4.3, "#7DB6E8", "clear water", 1.0), (1.3, "#7F1D1D", "much red colour", 0.02)):
        c.arrow((0.4, y + 0.6), (2.0, y + 0.6), color=visible(520), width=3.0)
        c.polygon([(2.25, y), (3.45, y), (3.55, y + 1.15), (2.15, y + 1.15)], fill=tint(ink, 0.35 if share < 1 else 0.7), color=None, layer=FILL)
        c.path([(2.12, y + 1.4), (2.25, y), (3.45, y), (3.58, y + 1.4)], color=INK, width=1.0)
        words(c, 2.85, y - 0.38, said)
        if share == 1:
            c.arrow((3.75, y + 0.6), (5.3, y + 0.6), color=visible(520), width=3.0)
        else:
            cross(c, 4.0, y + 0.6, 0.15)
        x0, w = 5.7, 5.6
        rect(c, x0, y + 0.25, x0 + w * share, y + 0.95, visible(520) if share == 1 else WRONG)
        c.path([(x0, y + 0.25), (x0 + w, y + 0.25), (x0 + w, y + 0.95), (x0, y + 0.95)], closed=True, color=INK, width=0.8)
        words(c, x0 + w + 0.2, y + 0.6, f"{100 * share:.0f} percent", INK if share == 1 else WRONG, pos="right")
    words(c, 0.4, 5.45, "green light", visible(520), pos="right")
    words(c, 5.7, 5.7, "light at 520 nm on the scale", pos="right")
    words(c, 6.0, 1.9, "stray light", WRONG, pos="right")
    model(c, 13.3, 6.3)


@figure("a3-04-check-dark-or-stray", size=(FULL, 2.7), kind="graph",
        alt="Two curves of the light that passes, in percent, against the wavelength from 440 to 660 nanometres. The curve of cup A falls to a round lowest point of 8 percent at 505 nanometres. The curve of cup B falls steeply and lies flat at 2 percent from 485 to 525 nanometres.")
def floor(c):
    page(c, FULL, 2.7)
    nm = np.linspace(440, 660, 221)
    for k, (name, top) in enumerate((("A", -math.log10((0.08 - 0.02) / 0.98)), ("B", 4.0))):
        x = 1.2 + 6.5 * k
        p = Plot(c, (x, 1.25, x + 5.4, 5.4), (440, 660), (0, 104))
        share = 100 * (0.98 * 10 ** -band(nm, 505, 46.6, top) + 0.02)
        low = nm[share < 2.4] if k else nm[share < 8.3]
        assert abs(share.min() - (2 if k else 8)) < 0.03 and (not k or (low[0], low[-1]) == (485, 525)), (share.min(), low[0], low[-1])
        p.points(nm, share, INK, 1.8)
        p.axes((440, 500, 560, 620), (0, 20, 40, 60, 80, 100), "wavelength, nm", "light through, percent")
        words(c, x + 5.0, 5.75, rf"\textbf{{{name}}}")
    model(c, 13.3, 6.45)
