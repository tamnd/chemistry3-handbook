"""A3, Chapter 4, Section 2: the box from above, its scale, three boxes, three errors, one known line, and three lines to read."""

from _a3_04 import (
    BACK,
    CARD,
    DISTURB,
    FULL,
    GREY,
    INK,
    LAMP,
    MERCURY,
    PART,
    RIGHT,
    WRONG,
    Plot,
    camera,
    figure,
    film,
    lamp,
    math,
    model,
    np,
    page,
    per_mm,
    place,
    rainbow,
    rect,
    tint,
    visible,
    wavelength,
    words,
)


@figure("a3-04-box-from-above", size=(FULL, 2.4), kind="apparatus",
        alt="From above: a lamp, a white paper before it, half a metre of air, and a box of 300 millimetres. In the wall of the box towards the lamp is a slit, and beside the slit a scale. At the other end is the film, and behind it a camera. White light goes straight from the slit to the camera. Broken lines show that the camera sees blue, green and red beside the slit on the scale, blue nearest to it.")
def above(c):
    page(c, FULL, 2.4)
    k = 0.0137                             # centimetres on the page for one millimetre
    paper, y = 1.35, 2.2
    slit = paper + 500 * k
    end = slit + 300 * k
    lo, hi = y - 0.5, y - 0.5 + 170 * k
    lamp(c, 0.55, y)
    c.segment((paper, y - 0.75), (paper, y + 0.75), color=GREY, width=2.0)
    c.path([(slit, lo), (end, lo), (end, hi), (slit, hi)], color=CARD, width=2.6)
    c.segment((slit, lo), (slit, y - 0.06), color=CARD, width=2.6)
    c.segment((slit, y + 0.06), (slit, hi), color=CARD, width=2.6)
    film(c, end, y - 0.35, y + 0.35, 4.0)
    camera(c, end + 0.12, y, 1.1, 0.28)
    c.polygon([(paper, y - 0.6), (slit, y), (paper, y + 0.6)], fill=LAMP, color=None, layer=BACK)
    c.polygon([(slit, y - 0.02), (slit, y + 0.02), (end, y + 0.12), (end, y - 0.12)], fill=LAMP, color=None, layer=BACK)
    c.segment((slit, y), (end, y), color=PART["source"], width=0.8)
    for nm in (450, 550, 650):
        v = y + place(nm) * k
        c.segment((end, y), (slit + 0.1, v), color=visible(nm), width=1.1, dash="dashed")
        rect(c, slit + 0.02, v - 0.07, slit + 0.16, v + 0.07, visible(nm))
    s = slit - 0.12                        # the scale of 130 mm beside the slit, with its zero at the slit
    c.segment((s, y), (s, y + 130 * k), color=INK, width=0.8)
    for mm in range(0, 131, 10):
        c.segment((s - (0.14 if mm % 50 == 0 else 0.08), y + mm * k), (s, y + mm * k), color=INK, width=0.6)
    for mm in (0, 50, 100):
        words(c, s - 0.22, y + mm * k, f"{mm}", pos="left", size="footnotesize", tick=True)
    words(c, slit - 1.0, 4.75, "scale, mm")
    c.segment((slit - 0.6, 4.5), (s - 0.05, y + 130 * k + 0.05), color=GREY, width=0.6)
    words(c, 0.55, 3.2, "lamp")
    words(c, paper + 0.1, 3.2, "white paper", pos="right")
    words(c, slit + 0.1, lo - 0.45, "slit", pos="center")
    c.segment((slit + 0.05, lo - 0.25), (slit, y - 0.1), color=GREY, width=0.6)
    words(c, end - 0.3, 4.75, "film", PART["selector"])
    c.segment((end - 0.25, 4.5), (end - 0.02, y + 0.4), color=GREY, width=0.6)
    words(c, end + 0.25, lo - 0.45, "camera", PART["detector"])
    for a, b, t in ((paper, slit, "500 mm"), (slit, end, "$L$ = 300 mm")):
        c.segment((a + 0.05, 0.75), (b - 0.05, 0.75), color=INK, width=0.7, arrow="<->")
        words(c, (a + b) / 2, 0.4, t)
    words(c, 10.0, 5.75, "the camera sees blue, green and red on the scale", GREY, pos="center")
    c.segment((9.2, 5.5), (slit + 0.22, y + place(650) * k + 0.12), color=GREY, width=0.6)


BOXES = ((300, 500, "300 mm, 500 slits in 1 mm"), (600, 500, "600 mm, 500 slits"), (300, 1000, "300 mm, 1,000 slits"))


@figure("a3-04-ruler-and-colours", size=(FULL, 3.0), kind="graph",
        alt="Wavelength from 400 to 700 nanometres against the place on the scale from 0 to 300 millimetres, for three boxes. For 300 millimetres and 500 slits the colours stand between 61 and 112 millimetres, and the curve is nearly straight. For 600 millimetres they stand between 122 and 224. For 1,000 slits they stand between 131 and 294, and this curve bends.")
def ruler(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 13.0, 6.7), (0, 300), (380, 720))
    p.axes(range(0, 301, 50), range(400, 701, 100), "place on the scale, mm", "wavelength, nm")
    ends = []
    for (length, lines, _), ink in zip(BOXES, (INK, RIGHT, DISTURB), strict=True):
        d = 1e6 / lines
        nm = np.linspace(400, 700, 80)
        x = [place(v, length, d) for v in nm]
        ends.append((round(x[0]), round(x[-1])))
        p.points(x, nm, ink, 2.0)
    assert ends == [(61, 112), (122, 224), (131, 294)]
    p.points((place(400), place(700)), (400, 700), WRONG, 1.1, dash="dashed")
    for x, y, t, ink in ((53, 560, "300 mm,", INK), (53, 533, "500 slits", INK), (140, 640, "600 mm,", RIGHT), (140, 613, "500 slits", RIGHT), (238, 500, "300 mm,", DISTURB), (238, 473, "1,000 slits", DISTURB)):
        p.text(x, y, t, ink)


@figure("a3-04-box-builder", size=(FULL, 2.6), kind="graph",
        alt="Three rows, each with a scale in millimetres and a band of colours from 400 to 700 nanometres. In a box of 300 millimetres with 500 slits the colours stand from 61 to 112 millimetres and fit. With 450 millimetres they stand from 92 to 168, and the scale ends at 130 in the green. In a box of 200 millimetres with 1,000 slits they stand from 87 to 196, and only blue and green fit.")
def builder(c):
    page(c, FULL, 2.6)
    p = Plot(c, (3.9, 0.95, 13.1, 6.0), (0, 200), (0, 1))
    p.axes(range(0, 201, 50), (), "place on the scale, mm", "", left=False)
    x = p.u(130)
    for k, (length, lines, name) in enumerate(((300, 500, "500 slits"), (450, 500, "500 slits"), (200, 1000, "1,000 slits"))):
        y, d = 4.75 - 1.55 * k, 1e6 / lines
        a, b = place(400, length, d), place(700, length, d)
        rainbow(c, p.u(a), p.u(b), y, y + 0.8, 400, 700, nm=lambda t, a=a, b=b, n=length, d=d: min(700, max(400, wavelength(a + t * (b - a), n, d))))
        c.segment((p.u(0), y), (x, y), color=INK, width=1.6)
        words(c, 3.7, y + 0.6, f"box of {length} mm,", pos="left")
        words(c, 3.7, y + 0.2, name, pos="left")
        if b > 130:
            rect(c, x, y - 0.02, p.u(b) + 0.03, y + 0.82, "white", layer=3, opacity=0.72)
    c.segment((x, 0.95), (x, 5.9), color=WRONG, width=1.2, dash="dashed")
    words(c, x, 6.2, "the scale ends at 130 mm", WRONG)


def errors(nm):
    """What half a millimetre in the place, 2 mm in the length and one percent in the film do at this wavelength."""
    s = nm / 2000
    return 0.5 * per_mm(nm), nm * (1 - s * s) / 300 * 2, 0.01 * nm


@figure("a3-04-three-errors-one-scale", size=(FULL, 2.7), kind="graph",
        alt="Uncertainty in nanometres against the wavelength from 400 to 700 nanometres. The place gives about 3 everywhere. The length gives 2.6 at 400 and 4.1 at 700. The film gives 4 at 400 and 7 at 700. All together give 5.7 at 400 and 8.6 at 700.")
def three(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.25, 10.4, 5.95), (400, 700), (0, 10))
    p.axes(range(400, 701, 50), range(0, 11, 2), "wavelength, nm", "uncertainty, nm")
    nm = np.linspace(400, 700, 90)
    rows = [[errors(v)[k] for v in nm] for k in range(3)]
    rows.append([math.sqrt(sum(e * e for e in errors(v))) for v in nm])
    assert [[round(e, 1) for e in (*errors(v), math.hypot(*errors(v)))] for v in (450, 546.074, 650)] == [[3.1, 2.8, 4.5, 6.2], [3.0, 3.4, 5.5, 7.1], [2.8, 3.9, 6.5, 8.1]], [[round(e, 2) for e in (*errors(v), math.hypot(*errors(v)))] for v in (450, 546.074, 650)]
    for y, name, ink, dash, w in zip(rows, ("place, 0.5 mm", "length, 2 mm", "film, 1 percent", "all three"), (GREY, DISTURB, PART["selector"], INK), ("dashed", "dotted", "solid", "solid"), (1.6, 2.0, 1.6, 2.6), strict=True):
        p.points(nm, y, ink, w, dash=dash)
        words(c, 10.6, p.v(y[-1]), name, ink, pos="right")


@figure("a3-04-one-known-line", size=(FULL, 2.75), kind="graph",
        alt="What the scale reads too much, against the wavelength from 400 to 700 nanometres. With the number on the packet a broken line rises from 4.0 to 7.0 nanometres. After one known line at 589 nanometres the full line lies on zero, in a grey band of about 4 nanometres to both sides.")
def known(c):
    page(c, FULL, 2.75)
    p = Plot(c, (1.4, 1.25, 10.2, 5.95), (400, 700), (-6, 9))
    nm, true = np.linspace(400, 700, 61), 1e6 / 505
    packet = [wavelength(place(v, 300, true)) - v for v in nm]
    assert (round(packet[0], 1), round(packet[-1], 1)) == (4.0, 7.0), (packet[0], packet[-1])
    k = 589.3

    def after(v, place_error=0.0, line_error=0.0, length_error=0.0):
        """The scale after one known line, with the errors of three lengths."""
        x, xk, n = place(v, 300, true) + place_error, place(k, 300, true) + line_error, 300 + length_error
        return wavelength(x, n, k * math.hypot(xk, n) / xk) - v

    left = [math.hypot(after(v, place_error=0.5), after(v, line_error=0.5), after(v, length_error=2)) for v in nm]
    assert 3.6 < min(left) and max(left) < 4.5, (min(left), max(left))
    p.axes(range(400, 701, 50), range(-6, 9, 2), "wavelength, nm", "the scale reads too much, nm")
    c.polygon([p.at(a, b) for a, b in zip(nm, left, strict=True)] + [p.at(a, -b) for a, b in zip(nm[::-1], left[::-1], strict=True)], fill=tint(GREY, 0.75), color=None, layer=BACK)
    p.points(nm, packet, DISTURB, 2.0, dash="dashed")
    p.points(nm, [after(v) for v in nm], RIGHT, 2.4)
    c.point(p.at(k, 0), color=RIGHT, r=3)
    p.text(k, -1.25, "known line, 589.3 nm", RIGHT)
    words(c, 10.4, p.v(packet[-1]) + 0.2, "number on", DISTURB, pos="right")
    words(c, 10.4, p.v(packet[-1]) - 0.22, "the packet", DISTURB, pos="right")
    words(c, 10.4, p.v(0) + 0.2, "after one", RIGHT, pos="right")
    words(c, 10.4, p.v(0) - 0.22, "known line", RIGHT, pos="right")
    model(c, 13.3, 6.6)


@figure("a3-04-check-read-the-place", size=(FULL, 1.75), kind="photograph",
        alt="A drawn photograph: a black strip over a scale from 50 to 110 millimetres with a mark at each millimetre. Three bright lines stand on it: a blue one at 67, a green one at 85, and a yellow one between 90 and 91 millimetres.")
def read(c):
    page(c, FULL, 1.75)
    x0, k = 0.75, 0.2
    at = [place(v) for v in (MERCURY[0], MERCURY[1], (MERCURY[2] + MERCURY[3]) / 2)]
    assert [round(v, 1) for v in at] == [67.0, 85.1, 90.6]
    rect(c, x0 - 0.3, 1.45, x0 + 60 * k + 0.3, 4.1, "#111111")
    for v, ink in zip(at, ("#5B7CFF", "#4ADE80", "#FDE047"), strict=True):
        u = x0 + (v - 50) * k
        rect(c, u - 0.05, 1.45, u + 0.05, 3.85, ink)
    for mm in range(50, 111):
        u = x0 + (mm - 50) * k
        c.segment((u, 1.4), (u, 1.4 - (0.32 if mm % 10 == 0 else 0.24 if mm % 5 == 0 else 0.15)), color=INK, width=0.8 if mm % 5 == 0 else 0.5)
        if mm % 10 == 0:
            words(c, u, 0.8, f"{mm}")
    c.segment((x0 - 0.3, 1.4), (x0 + 60 * k + 0.3, 1.4), color=INK, width=0.8)
    words(c, x0 + 30 * k, 0.32, "millimetres from the slit")
