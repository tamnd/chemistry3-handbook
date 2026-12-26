"""A3, Chapter 4, Sections 6 and 7: the table of the lab, what one picture holds, an empty graph, a report, and two lines of an open file."""

from _a3_04 import (
    ANALYTE,
    CARD,
    DISTURB,
    FILL,
    FULL,
    GREY,
    INK,
    LAMP,
    PART,
    ROOT,
    Plot,
    band,
    camera,
    figure,
    film,
    lamp,
    model,
    np,
    page,
    place,
    rainbow,
    rect,
    tint,
    visible,
    wavelength,
    words,
)

DYE = (505, 60, 0.9)                      # the model colour: middle and width in nm, and the absorbance at the top


@figure("a3-04-lab-box-and-phone", size=(FULL, 2.2), kind="apparatus",
        alt="From the side: a lamp on a pile of books, a white paper before it, half a metre of air, then a tray with a clear cup, half full. Close behind the cup stands the box. Its slit is tall, and the surface of the water stands at half of its height. At the other end of the box are the film and the camera of a phone.")
def table(c):
    page(c, FULL, 2.2)
    t = 1.0
    c.segment((0.2, t), (13.26, t), color=INK, width=2.0)
    for k in range(4):
        rect(c, 0.35, t + 0.42 * k + 0.02, 1.75, t + 0.42 * k + 0.4, tint(GREY, 0.75), GREY, 0.8)
    lamp(c, 1.0, 3.6, 0.38)
    c.segment((1.0, 2.7), (1.0, 3.2), color=PART["source"], width=2.4)
    c.segment((2.2, t), (2.2, 5.1), color=GREY, width=2.2)
    words(c, 0.95, 4.4, "lamp")
    words(c, 2.35, 5.0, "white paper", pos="right")
    rect(c, 5.95, t + 0.03, 7.55, t + 0.17, tint(ANALYTE, 0.75), ANALYTE, 0.8)
    x0, x1, y1, a, b = 7.75, 12.4, 4.6, 2.1, 3.5
    c.polygon([(2.25, 1.8), (2.25, 4.4), (x0, b), (x0, a)], fill=LAMP, color=None, layer=0)
    level = (a + b) / 2
    c.polygon([(6.25, t + 0.2), (7.3, t + 0.2), (7.3 + 0.12 * 0.7, level), (6.25 - 0.12 * 0.7, level)], fill=tint(DISTURB, 0.55), color=None, layer=FILL)
    c.path([(6.12, 3.9), (6.25, t + 0.2), (7.3, t + 0.2), (7.43, 3.9)], color=INK, width=1.0)
    c.segment((6.15, level), (7.4, level), color=DISTURB, width=1.0)
    rect(c, 6.4, 1.32, 7.15, 1.75, "white", INK, 0.7)
    words(c, 6.78, 1.53, "LAB")
    c.path([(x0, a), (x0, t + 0.05), (x1, t + 0.05), (x1, y1), (x0, y1), (x0, b)], color=CARD, width=3.0)
    film(c, x1, 2.2, 3.4, 4.5)
    camera(c, x1 + 0.16, 2.8, 1.8, 0.34)
    c.segment((x0 + 0.1, 3.15), (x1 - 0.1, 2.95), color=PART["source"], width=1.4)
    c.segment((x0 + 0.1, 2.45), (x1 - 0.1, 2.65), color=DISTURB, width=1.4)
    words(c, 10.0, 3.45, "past the water", PART["source"])
    words(c, 10.0, 2.1, "through the water", DISTURB)
    words(c, 6.35, 4.95, "cup on a tray")
    words(c, x0, 4.95, "slit")
    c.segment((x0, 4.72), (x0, b + 0.05), color=GREY, width=0.6)
    words(c, 10.2, 4.95, "box", CARD)
    words(c, 12.55, 4.95, "film, camera")
    words(c, 0.35, 0.5, "books", pos="right")
    c.segment((2.25, 0.5), (x0 - 0.05, 0.5), color=INK, width=0.7, arrow="<->")
    rect(c, 3.95, 0.25, 6.05, 0.75, "white")
    words(c, 5.0, 0.5, "half a metre")


@figure("a3-04-lab-one-picture", size=(FULL, 2.6), kind="photograph",
        alt="A drawn photograph. Two bands of colour lie one above the other, from violet to red. The upper band went past the water and is bright everywhere. The lower band went through the water and is dark from blue-green to green. Under them is the scale from 60 to 110 millimetres, and under it the wavelengths.")
def picture(c):
    page(c, FULL, 2.6)
    x0, k, lo, hi = 0.6, 0.24, 60, 110

    def nm(t):
        return min(700, max(400, wavelength(lo + t * (hi - lo))))

    end = x0 + (hi - lo) * k
    rect(c, x0 - 0.2, 1.75, end + 0.2, 6.0, "#111111", layer=0)
    a, b = place(405), hi
    for y, share in ((4.1, None), (2.35, lambda v: 10 ** -float(band(v, *DYE)))):
        rainbow(c, x0 + (a - lo) * k, end, y, y + 1.55, 405, 700, nm=lambda t: nm((a + t * (b - a) - lo) / (hi - lo)), strips=100, share=share)
    words(c, x0 + 0.1, 6.3, "above: past the water; below: through the water", pos="right")
    for mm in range(lo, hi + 1):
        u = x0 + (mm - lo) * k
        c.segment((u, 1.7), (u, 1.7 - (0.26 if mm % 10 == 0 else 0.13)), color=INK, width=0.7 if mm % 10 == 0 else 0.5)
        if mm % 10 == 0:
            words(c, u, 1.15, f"{mm} mm" if mm in (lo, hi) else f"{mm}")
    for v in (450, 500, 550, 600, 650):
        u = x0 + (place(v) - lo) * k
        words(c, u, 0.45, f"{v} nm" if v == 450 else f"{v}", visible(v))
        c.segment((u, 0.72), (u, 0.92), color=visible(v), width=1.4)
    model(c, 13.3, 6.3)


@figure("a3-04-lab-absorbance-of-a-colour", size=(FULL, 2.9), kind="graph",
        alt="An empty graph with squares. Along the bottom the wavelength from 440 to 660 nanometres with a line for each 20 nanometres, upwards the absorbance from 0 to 1.2. A faint curve of a model colour has its top at 505 nanometres and 0.9.")
def empty(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.2, 1.25, 13.0, 6.3), (430, 670), (0, 1.25))
    for v in range(440, 661, 20):
        p.upright(v, color=tint(GREY, 0.7), width=0.6, dash="solid")
    p.axes(range(440, 661, 20), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), "wavelength, nm", "absorbance", grid=True)
    nm = np.linspace(430, 670, 121)
    p.points(nm, band(nm, *DYE), tint(ANALYTE, 0.55), 1.6, dash="dashed")
    p.text(548, 0.62, "a model colour, not yours", GREY, pos="right", halo=True)


@figure("a3-04-lab-four-numbers", size=(FULL, 2.8), kind="drawing",
        alt="An empty form for the report. At the top places for the names of the box and the phone. Then four lines with places for a number and its uncertainty: top of the hill in nanometres, bandwidth in nanometres, scatter of twenty blanks in percent, smallest amount in drops in a litre. At the bottom a line that begins with: I did not test.")
def report(c):
    page(c, FULL, 2.8)
    c.rounded_rect(0.25, 0.25, 13.2, 6.9, 0.14, color=INK, width=1.0, fill="white", layer=FILL)

    def blank(a, b, y):
        c.segment((a, y - 0.2), (b, y - 0.2), color=GREY, width=0.8, dash="dotted")

    words(c, 0.6, 6.4, "Box:", pos="right")
    blank(1.6, 6.2, 6.4)
    words(c, 6.6, 6.4, "Phone:", pos="right")
    blank(8.0, 12.8, 6.4)
    for k, (a, unit) in enumerate((("1. Top of the hill", "nm"), ("2. Bandwidth of the slit", "nm"), ("3. Scatter of twenty blanks", "percent"), ("4. Smallest amount", "drops in a litre"))):
        y = 5.35 - 0.95 * k
        c.segment((0.6, y + 0.48), (12.85, y + 0.48), color=tint(GREY, 0.6), width=0.6)
        words(c, 0.6, y, a, pos="right")
        blank(6.0, 7.8, y)
        words(c, 8.1, y, "±")
        blank(8.4, 9.9, y)
        words(c, 10.1, y, unit, pos="right")
    c.segment((0.6, 1.98), (12.85, 1.98), color=tint(GREY, 0.6), width=0.6)
    words(c, 0.6, 1.4, "I did not test", pos="right")
    blank(3.3, 12.8, 1.4)
    blank(0.6, 12.8, 0.75)


@figure("a3-04-data-lab-line-by-eye", size=(FULL, 2.7), kind="spectrum",
        alt="Dots from 576 to 580 nanometres show two sharp lines. The first has its top at 576.86 and the second at 579.09 nanometres, and they reach about 57,000 and 59,000. Between them the light falls to 32,000, and beside them it lies between 31,000 and 34,000.")
def yellow(c):
    page(c, FULL, 2.7)
    a = np.loadtxt(ROOT / "data/A3/mercury-lamp-open/raw/MercuryLampGrating1200Slit25.dat")
    keep = (a[:, 0] >= 5760) & (a[:, 0] <= 5800)
    x, y = a[keep, 0] / 10, a[keep, 1] / 1000
    first, second = x[x < 578][y[x < 578].argmax()], x[x > 578][y[x > 578].argmax()]
    assert (round(first, 2), round(second, 2)) == (576.86, 579.09), (first, second)
    p = Plot(c, (1.4, 1.25, 13.0, 5.9), (576, 580), (25, 62))
    p.axes((576, 577, 578, 579, 580), (30, 40, 50, 60), "wavelength in the file, nm", "light, thousands of counts")
    p.dots(x, y, 1.1, visible(578))
    for v in range(5760, 5801):
        if v % 10:
            c.segment((p.u(v / 10), 1.25), (p.u(v / 10), 1.17), color=INK, width=0.5)
