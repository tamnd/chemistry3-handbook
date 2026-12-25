"""A3, Chapter 4: the first page, the wrong idea of the pixels, two problems with an answer, and the summary."""

from _a3_04 import (
    ANALYTE,
    CARD,
    DISTURB,
    FULL,
    GREY,
    INK,
    MERCURY,
    NARROW,
    PART,
    WRONG,
    Plot,
    angle,
    card,
    figure,
    film,
    math,
    model,
    np,
    page,
    per_mm,
    place,
    rainbow,
    rect,
    shown,
    tint,
    visible,
    way,
    words,
)

NIGHT = "#0B1020"


def seen(c, x, y, k, r, x0, x1):
    """A lamp through the film at the middle x, with its first order on both sides, k centimetres for the tangent 1."""
    for side in (-1, 1):
        a, b = (x + side * k * math.tan(math.radians(angle(v))) for v in (400, 700))
        assert x0 < min(a, b) and max(a, b) < x1
        rainbow(c, min(a, b), max(a, b), y - r, y + r, 400, 700, nm=(lambda t, s=side: 2000 * math.sin(math.atan(math.tan(math.radians(angle(400))) + (t if s > 0 else 1 - t) * (math.tan(math.radians(angle(700))) - math.tan(math.radians(angle(400))))))))
    c.circle((x, y), r, fill="#FFFDF0", color="#FFFDF0", width=0.5)


@figure("a3-04-opening-three-lamps", size=(FULL, 1.9), kind="photograph",
        alt="A dark room, drawn. In the middle is the round white spot of a covered lamp. To its left and to its right lies a band of colours. In both bands violet and blue are next to the lamp, then come green, yellow and orange, and red is farthest away.")
def lamps(c):
    page(c, FULL, 1.9)
    rect(c, 0.15, 0.75, 13.3, 4.65, NIGHT, layer=0)
    seen(c, 6.73, 2.7, 15.5, 0.62, 0.3, 13.2)
    words(c, 6.73, 0.35, "the lamp")
    words(c, 2.3, 0.35, "its colours, once")
    words(c, 11.15, 0.35, "and once more")


@figure("a3-04-three-views-grating", size=(FULL, 2.75), kind="three-views",
        alt="Three views. Left: a white lamp in the dark with a band of colours at its side. Middle: a wall with five slits, circles of waves around each slit, and one direction in which a straight line touches waves from all the slits. Right: a triangle with the long side d, the angle theta and the short side lambda, and the rule d sin theta equals lambda.")
def views(c):
    page(c, FULL, 2.75)
    for x, t in ((2.15, "What you see"), (6.75, "Waves from many slits"), (11.35, "The rule")):
        words(c, x, 6.6, rf"\textbf{{{t}}}")
    rect(c, 0.15, 1.6, 4.15, 5.9, NIGHT, layer=0)
    y, r, k = 3.75, 0.4, 8.2
    a, b = (1.0 + k * math.tan(math.radians(angle(v))) for v in (400, 700))
    rainbow(c, a, b, y - r, y + r, 400, 700)
    c.circle((0.75, y), r, fill="#FFFDF0", color="#FFFDF0", width=0.5)
    words(c, 2.15, 1.1, "lamp and colours")
    x, d, lam = 5.0, 0.85, 0.38
    t = math.asin(lam / d)
    slits = [(x, 2.05 + d * j) for j in range(5)]
    edge = 1.5
    for s in slits:
        c.segment((x, edge), (x, s[1] - 0.09), color=PART["selector"], width=3.0)
        edge = s[1] + 0.09
    c.segment((x, edge), (x, 6.0), color=PART["selector"], width=3.0)
    n = 6
    for j, s in enumerate(slits):          # the slit j is n - j waves behind the line that touches all the waves
        for q in range(1, n - j + 1):
            c.arc(s, q * lam, -6, 62, color=ANALYTE if q == n - j else tint(ANALYTE, 0.55), width=1.5 if q == n - j else 0.7)
    deg = math.degrees(t)
    p, q = way(slits[0], deg, n * lam), way(slits[4], deg, (n - 4) * lam)
    assert abs((q[0] - p[0]) * math.cos(t) + (q[1] - p[1]) * math.sin(t)) < 1e-9
    u = ((q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q))
    c.segment((p[0] - 0.35 * u[0], p[1] - 0.35 * u[1]), (q[0] + 0.35 * u[0], q[1] + 0.35 * u[1]), color=DISTURB, width=1.8)
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.arrow(m, way(m, deg, 1.15), color=DISTURB, width=1.8)
    words(c, 6.75, 1.1, "in step")
    a, h, e = (10.0, 2.7), 2.6, math.radians(27)
    top = (a[0], a[1] + h)
    foot = (a[0] + h * math.sin(e) * math.cos(e), a[1] + h * math.sin(e) ** 2)
    c.path([a, top, foot], closed=True, color=INK, width=1.4)
    c.segment(a, foot, color=DISTURB, width=3.0)
    c.arc(top, 0.95, -90, -90 + 27, color=GREY, width=0.9)
    words(c, top[0] + 0.32, top[1] - 1.25, r"$\theta$", GREY)
    words(c, a[0] - 0.3, a[1] + h / 2, "$d$")
    words(c, foot[0] - 0.2, a[1] + 0.05, r"$\lambda$", DISTURB)
    words(c, 11.35, 1.85, r"$d\,\sin\theta = \lambda$")
    words(c, 11.35, 1.1, "550 nm goes to 16°")
    assert round(angle(550)) == 16


@figure("a3-04-misconception-more-pixels", size=(FULL, 2.6), kind="graph",
        alt="The green line at 546 nanometres twice. On the left there is a point for each nanometre, and three points lie on top of the line. On the right there is a point for each 0.22 nanometres, and about 13 points lie on top. The line is 3 nanometres wide in both.")
def pixels(c):
    page(c, FULL, 2.6)
    mid = MERCURY[1]
    w = 0.5 * per_mm(mid)
    assert round(w, 1) == 3.0
    for k, (step, many, head) in enumerate(((1.0, 3, "a point for each 1 nm"), (0.22, 13, "a point for each 0.22 nm"))):
        x = 0.7 + 6.6 * k
        p = Plot(c, (x, 1.25, x + 5.6, 4.9), (541, 551), (0, 1.2))
        at = np.arange(mid - step * int((mid - 541) / step), 551, step)
        y = np.where(np.abs(at - mid) < w / 2, 1.0, 0.0)
        assert int(y.sum()) == many, int(y.sum())
        p.points(at, y, visible(mid), 1.2)
        p.dots(at, y, 1.7 if k else 2.6, visible(mid))
        p.axes(range(542, 551, 2), (), "wavelength, nm", "")
        words(c, x + 2.8, 6.0, head)
        a, b = p.at(mid - w / 2, 1.12), p.at(mid + w / 2, 1.12)
        c.segment(a, b, color=INK, width=0.8, arrow="<->")
        words(c, (a[0] + b[0]) / 2, a[1] + 0.32, "3.0 nm")
    model(c, 13.3, 6.4)


def wall(c, x, y0, k, end, step=10):
    """The scale on the wall, upwards from the slit, k centimetres for one millimetre."""
    for mm in range(0, end + 1, step):
        long = mm % 50 == 0
        c.segment((x - (0.2 if long else 0.1), y0 + mm * k), (x, y0 + mm * k), color=INK, width=0.7)
        if long:
            words(c, x - 0.3, y0 + mm * k, f"{mm}", pos="left")


@figure("a3-04-problem-two-films", size=(NARROW, 2.7), kind="apparatus",
        alt="The box from above, 300 millimetres long and 170 millimetres wide. The slit is at the lower end of the left wall, and a scale goes up from it to 170 millimetres. The film is at the right end, straight opposite the slit. Its number of slits is left open, with a question mark.")
def films(c):
    page(c, NARROW, 2.7)
    k, x, y = 0.0275, 1.7, 1.4
    end, top = x + 300 * k, y + 170 * k
    c.path([(x, y - 0.35), (end, y - 0.35), (end, top), (x, top)], closed=True, color=CARD, width=2.6)
    c.segment((x, y - 0.06), (x, y + 0.06), color="white", width=4.0)
    wall(c, x, y, k, 170)
    film(c, end, y - 0.25, y + 0.45, 5.0)
    c.arrow((0.4, y), (end - 0.15, y), color=PART["source"], width=1.6)
    words(c, x + 0.3, y + 0.35, "slit", pos="right")
    words(c, end - 0.3, y + 0.75, "500 or 1,000 slits in 1 mm", PART["selector"], pos="left")
    words(c, x + 0.3, top - 0.45, "wall for the scale, mm", pos="right")
    words(c, x + 1.5, y + 2.4, "450, 550, 650 nm: where?", DISTURB, pos="right")
    c.segment((x, 0.6), (end, 0.6), color=INK, width=0.7, arrow="<->")
    rect(c, 4.8, 0.35, 6.9, 0.85, "white")
    words(c, 5.85, 0.6, "300 mm")


@figure("a3-04-answer-two-films", size=(FULL, 2.2), kind="graph",
        alt="Two scales from 0 to 270 millimetres. With 500 slits in a millimetre 450, 550 and 650 nanometres stand at 69, 86 and 103 millimetres. With 1,000 slits they stand at 151, 198 and 257 millimetres. The wall ends at 170 millimetres, so green and red of the second film fall beside it.")
def answer(c):
    page(c, FULL, 2.2)
    p = Plot(c, (2.9, 1.0, 13.1, 4.7), (0, 270), (0, 1))
    end = p.u(170)
    for y, lines, want in ((3.4, 500, [69, 86, 103]), (1.75, 1000, [151, 198, 257])):
        at = [place(v, 300, 1e6 / lines) for v in (450, 550, 650)]
        assert [round(v) for v in at] == want
        words(c, 2.6, y + 0.2, f"{lines:,} slits", pos="left")
        c.segment((p.u(0), y), (end, y), color=INK, width=2.0)
        c.segment((end, y), (p.u(270), y), color=GREY, width=0.8, dash="dashed")
        for v, u in zip((450, 550, 650), at, strict=True):
            c.segment((p.u(u), y), (p.u(u), y + 0.5), color=visible(v), width=3.0)
            words(c, p.u(u), y + 0.8, f"{u:.0f}", visible(v))
    p.axes(range(0, 271, 50), (), "place, mm", "", left=False)
    c.segment((end, 1.0), (end, 4.75), color=WRONG, width=1.1, dash="dashed")
    words(c, end, 5.05, "the wall ends at 170 mm", WRONG)


@figure("a3-04-problem-flat-bottom", size=(NARROW, 2.6), kind="graph",
        alt="Five points of the absorbance shown against the drops in a litre. At 5, 10 and 20 drops the points rise nearly in a straight line to 0.24, 0.48 and 0.93. At 40 drops it is 1.53, and at 80 drops only 1.70.")
def flat(c):
    page(c, NARROW, 2.6)
    p = Plot(c, (1.4, 1.25, 11.5, 5.7), (0, 85), (0, 2.0))
    drops, got = (5, 10, 20, 40, 80), (0.243, 0.482, 0.928, 1.526, 1.697)
    assert [round(float(shown(0.05 * v, 0.02)), 3) for v in drops] == list(got), [round(float(shown(0.05 * v, 0.02)), 3) for v in drops]
    p.axes(range(0, 81, 20), (0, 0.5, 1.0, 1.5, 2.0), "drops in a litre", "absorbance shown")
    p.dots(drops, got, 3.0, ANALYTE)
    model(c, 11.9, 6.2)


@figure("a3-04-summary-what-money-buys", size=(FULL, 2.9), kind="drawing",
        alt="Four cards. Slit: decides how fine the picture is and how much light comes in; in the box 0.5 millimetres give 3 nanometres. Grating: decides how far the colours go apart; in the box 1 millimetre is worth 6 nanometres. Darkness: decides how high the roof of the absorbance is; in the box tape and black paper. Scale: decides how true a wavelength is; in the box plus or minus 7 nanometres.")
def money(c):
    page(c, FULL, 2.9)
    assert round(per_mm(500)) == 6 and round(0.5 * per_mm(546.1), 1) == 3.0
    ink = PART["selector"]
    for k, (head, one, two, colour) in enumerate((("Slit", "decides the detail and the light", "the box: 0.5 mm, which is 3 nm", ink), ("Grating", "decides how far colours go apart", "the box: 6 nm on each millimetre", ink),
                                                  ("Darkness", "decides how high the roof is", "the box: tape and black paper", GREY), ("Scale", "decides how true a wavelength is", "the box: ± 7 nm", PART["number"]))):
        x, y = 0.2 + 6.65 * (k % 2), 3.85 - 3.55 * (k // 2)
        card(c, x, y, x + 6.4, y + 3.2, colour, tint(colour, 0.94))
        words(c, x + 1.75, y + 2.7, rf"\textbf{{{head}}}", colour, pos="right")
        words(c, x + 0.3, y + 1.2, one, pos="right")
        words(c, x + 0.3, y + 0.55, two, colour, pos="right")
        if k == 0:
            rect(c, x + 0.35, y + 1.75, x + 0.75, y + 2.9, tint(ink, 0.4))
            rect(c, x + 0.9, y + 1.75, x + 1.3, y + 2.9, tint(ink, 0.4))
        elif k == 1:
            film(c, x + 0.45, y + 1.75, y + 2.95, 3.0)
            for nm in (430, 540, 650):
                c.segment((x + 0.5, y + 2.0), way((x + 0.5, y + 2.0), 1.6 * angle(nm), 0.95), color=visible(nm), width=1.6)
        elif k == 2:
            rect(c, x + 0.35, y + 1.8, x + 1.35, y + 2.85, "#111111", CARD, 2.4)
        else:
            c.segment((x + 0.3, y + 2.0), (x + 1.45, y + 2.0), color=INK, width=1.0)
            for j in range(11):
                c.segment((x + 0.35 + 0.105 * j, y + 2.0), (x + 0.35 + 0.105 * j, y + (2.55 if j % 5 == 0 else 2.3)), color=INK, width=0.8)
