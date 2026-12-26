"""A3, Chapter 4, Section 5: a monochromator, a turning grating, a row of detectors, the box beside a machine, and an open spectrum."""

import csv

from _a3_04 import (
    ANALYTE,
    FULL,
    GREY,
    INK,
    LAMP,
    MERCURY,
    NARROW,
    PART,
    ROOT,
    WRONG,
    Plot,
    card,
    figure,
    five,
    math,
    np,
    page,
    rect,
    tint,
    visible,
    way,
    words,
)

SELECT, MIRROR = PART["selector"], "#64748B"


def bent(c, x, y, h, bow=0.18):
    """A curved mirror, hollow towards the left."""
    ys = np.linspace(-h / 2, h / 2, 24)
    c.path([(x - bow * (2 * v / h) ** 2, y + v) for v in ys], color=MIRROR, width=3.2)


@figure("a3-04-slit-grating-slit", size=(FULL, 3.1), kind="apparatus",
        alt="A box with two slits in its left wall and two curved mirrors at its right end. White light comes in through the lower slit, spreads to the lower mirror, and goes as parallel rays to a grating on the left. Blue, green and red leave the grating in three directions. The upper mirror throws each colour on its own place of the left wall. Green meets the upper slit and goes out.")
def mono(c):
    page(c, FULL, 3.1)
    wall = 2.6
    lower, upper = 1.55, 6.1
    for a, b in ((0.55, lower - 0.08), (lower + 0.08, upper - 0.08), (upper + 0.08, 7.3)):
        c.segment((wall, a), (wall, b), color=INK, width=2.4)
    c.path([(wall, 0.55), (12.6, 0.55), (12.6, 7.3), (wall, 7.3)], color=INK, width=2.4)
    m1, m2, g = (12.0, 1.7), (12.0, 5.9), (4.6, 3.75)
    bent(c, *m1, 1.5)
    bent(c, *m2, 2.3)
    c.segment((g[0] - 0.28, g[1] - 0.6), (g[0] + 0.05, g[1] + 0.6), color=SELECT, width=4.0)
    c.arrow((0.9, lower), (wall - 0.1, lower), color=PART["source"], width=2.0)
    source = PART["source"]
    c.polygon([(wall, lower), (11.9, 1.15), (11.9, 2.25)], fill=LAMP, color=None)
    for v in (1.15, 2.25):
        c.segment((wall, lower), (11.88, v), color=source, width=0.9)
    for v, w in ((1.15, -0.42), (2.25, 0.42)):
        c.segment((11.88, v), (g[0] + 0.05, g[1] + w), color=source, width=0.9)
    for nm, hit, land in ((450, 5.05, 5.35), (530, 5.85, upper), (650, 6.65, 6.85)):
        for w in (-0.38, 0.38):
            c.segment((g[0] + 0.05, g[1] + w), (11.9, hit + 0.9 * w), color=visible(nm), width=0.9)
            c.segment((11.9, hit + 0.9 * w), (wall, land), color=visible(nm), width=0.9)
        rect(c, wall - 0.02, land - 0.05, wall + 0.12, land + 0.05, visible(nm))
    c.arrow((wall - 0.1, upper), (0.9, upper), color=visible(530), width=2.2)
    words(c, 1.6, lower + 0.45, "white light")
    words(c, 1.6, upper + 0.45, "one colour", visible(530))
    words(c, 2.4, lower - 0.55, "first slit", pos="left")
    words(c, 2.4, upper - 0.5, "second slit", pos="left")
    words(c, 3.95, g[1] + 0.1, "grating", SELECT, pos="left")
    words(c, 10.9, 3.75, "two curved mirrors", MIRROR)
    c.segment((11.4, 3.45), (11.95, 2.5), color=GREY, width=0.6)
    c.segment((11.4, 4.05), (11.95, 4.7), color=GREY, width=0.6)


def turned(nm, spacing=1e6 / 1200, half=15.0):
    """How far a grating is turned when this wavelength goes out, for a fixed angle of twice half between the two ways."""
    return math.degrees(math.asin(nm / (2 * spacing * math.cos(math.radians(half)))))


@figure("a3-04-turn-the-grating", size=(FULL, 2.7), kind="drawing",
        alt="Three positions of a grating with 1,200 lines in a millimetre. Turned by 14.4 degrees it sends 400 nanometres to the slit, with a guest of 200. Turned by 21.9 degrees it sends 600 nanometres, with a guest of 300. Turned by 29.8 degrees it sends 800 nanometres, with a guest of 400 nanometres. The ways in and out stay the same.")
def turn(c):
    page(c, FULL, 2.7)
    for k, (nm, t) in enumerate(((400, 14.4), (600, 21.9), (800, 29.8))):
        assert round(turned(nm), 1) == t
        x = 0.35 + 4.45 * k
        p, ink = (x + 3.2, 4.0), visible(min(nm, 770))
        a, b = way(p, 180 + 15, 2.9), way(p, 180 - 15, 2.9)
        c.arrow(a, way(p, 195, 0.15), color=PART["source"], width=1.8)
        c.arrow(way(p, 165, 0.15), b, color=ink if nm < 780 else INK, width=2.2)
        c.segment((b[0] - 0.08, b[1] + 0.1), (b[0] - 0.08, b[1] + 0.65), color=INK, width=2.4)
        c.segment((b[0] - 0.08, b[1] - 0.1), (b[0] - 0.08, b[1] - 0.5), color=INK, width=2.4)
        c.segment(p, way(p, 180, 1.9), color=GREY, width=0.7, dash="dashed")
        normal = 180 + t
        c.segment(p, way(p, normal, 1.9), color=SELECT, width=0.8, dash="dashed")
        u, v = way(p, normal + 90, 0.85), way(p, normal - 90, 0.85)
        c.segment(u, v, color=SELECT, width=4.0)
        c.arc(p, 1.5, 180, normal, color=SELECT, width=0.9)
        words(c, x + 2.1, 2.05, f"turned by {t}°", SELECT)
        words(c, x + 2.1, 1.35, f"goes out: {nm} nm", ink if nm < 780 else INK)
        words(c, x + 2.1, 0.7, f"guest: {nm // 2} nm", WRONG)
    words(c, 6.7, 6.35, "the ways in and out stay, the grating turns", GREY)


@figure("a3-04-row-of-detectors", size=(FULL, 2.7), kind="apparatus",
        alt="White light comes through one slit to a grating. The colours leave it in many directions and fall on a row of 16 small detectors, from violet to red. Beside each detector a bar shows its reading, so that the row draws a whole spectrum at once.")
def row(c):
    page(c, FULL, 2.7)
    y = 3.4
    c.arrow((0.4, y), (1.9, y), color=PART["source"], width=2.0)
    for a, b in ((y - 1.1, y - 0.09), (y + 0.09, y + 1.1)):
        c.segment((2.05, a), (2.05, b), color=INK, width=2.4)
    c.segment((2.2, y), (4.5, y), color=PART["source"], width=1.4)
    c.segment((4.6, y - 0.75), (4.6, y + 0.75), color=SELECT, width=4.0)
    words(c, 2.05, y - 1.45, "one slit")
    words(c, 4.6, y - 1.15, "grating", SELECT)
    x, h, y0 = 9.2, 0.33, 0.75
    share = (0.15, 0.3, 0.55, 0.8, 0.92, 0.95, 0.8, 0.5, 0.25, 0.2, 0.35, 0.65, 0.88, 0.96, 0.9, 0.7)
    for k, s in enumerate(share):
        v, ink = y0 + k * h, visible(410 + 18 * k)
        c.segment((4.7, y), (x - 0.05, v + h / 2), color=ink, width=0.8)
        rect(c, x, v + 0.02, x + 0.34, v + h - 0.02, tint(PART["detector"], 0.7), PART["detector"], 0.8)
        rect(c, x + 0.55, v + 0.05, x + 0.55 + 3.0 * s, v + h - 0.05, ink)
    words(c, x + 0.17, y0 + 16 * h + 0.32, "16 detectors", PART["detector"], pos="left")
    words(c, x + 0.55, y0 + 16 * h + 0.32, "16 readings at once", pos="right")


@figure("a3-04-cardboard-beside-machine", size=(FULL, 3.2), kind="apparatus",
        alt="Two rows of five coloured boxes. The box of cardboard has a lamp behind paper, a cup, a gap and a film, a phone, and a ruler with a rule. The machine has a steady lamp, then slits and a turning grating, then the sample and beside it the blank, then a tube or a chip, then a program with a tested scale.")
def beside(c):
    page(c, FULL, 3.2)
    words(c, 0.2, 7.75, r"\textbf{The box of cardboard}", pos="right")
    five(c, 0.2, 13.26, 6.75, names={"source": ("lamp behind", "paper"), "sample": ("cup of", "coloured water"), "selector": ("gap and film,", "500 lines"), "detector": ("chip of", "a phone"), "number": ("ruler and", "rule")})
    words(c, 0.2, 4.55, r"\textbf{A machine}", pos="right")
    at = five(c, 0.2, 13.26, 3.2, order=("source", "selector", "sample", "detector", "number"), h=1.0,
              names={"source": ("steady lamp",), "detector": ("tube or chip",), "number": ("program and", "tested scale")})
    words(c, at["selector"][0], 2.4, "slits, grating,")
    words(c, at["selector"][0], 2.0, "1,200 lines")
    x, w = at["sample"][0], 1.13
    c.rounded_rect(x - w, 1.0, x + w, 2.0, 0.12, color=GREY, width=0.9, fill="white")
    words(c, x, 1.5, "blank", GREY)
    a, b = at["selector"][0] + w, at["detector"][0] - w
    c.path([(a + 0.1, 3.0), (a + 0.21, 3.0), (a + 0.21, 1.5), (x - w - 0.03, 1.5)], color=GREY, width=1.2, arrow="->")
    c.path([(x + w + 0.03, 1.5), (b - 0.21, 1.5), (b - 0.21, 3.0), (b - 0.02, 3.0)], color=GREY, width=1.2, arrow="->")
    words(c, x, 0.55, "half of the light", GREY)


def lamp_file():
    """The open file: wavelength in nm and light."""
    a = np.loadtxt(ROOT / "data/A3/mercury-lamp-open/raw/MercuryLampGrating1200Slit25.dat")
    return a[:-1, 0] / 10, a[:-1, 1]        # the last point jumps at the edge of the picture


@figure("a3-04-spectrum-of-mercury", size=(FULL, 2.9), kind="spectrum",
        alt="The light of a fluorescent lamp from 410 to 647 nanometres. Sharp lines stand at 435.8, 546.1, 577.0 and 579.1 nanometres, marked with mercury. The line at 435.8 is low. Two broad hills lie near 510 and 588 nanometres, and a small line without a mark stands near 615.")
def mercury(c):
    page(c, FULL, 2.9)
    x, y = lamp_file()
    assert (round(x[0], 1), round(x[-1], 1)) == (409.6, 646.7)
    edges = np.arange(409.6, 646.8, 0.15)
    k = np.digitize(x, edges)
    mids, tops = [], []
    for j in range(1, len(edges)):
        got = y[k == j]
        if len(got):
            mids.append(edges[j - 1] + 0.075)
            tops.append(float(got.max()))
    tops = np.array(tops) / max(tops)
    p = Plot(c, (0.6, 1.25, 13.1, 5.6), (405, 650), (0, 1.04))
    p.points(mids, tops, INK, 0.9)
    p.axes(range(420, 651, 40), (), "wavelength, nm", "")
    words(c, 0.6, 7.0, "light", pos="right")
    for v, t in zip(MERCURY, ("435.8", "546.1", "577.0", "579.1"), strict=True):
        u = p.u(v)
        c.segment((u, 5.7), (u, 6.1), color=visible(v), width=1.8)
        words(c, u + {"577.0": -0.42, "579.1": 0.42}.get(t, 0), 6.4, t, visible(v))
    words(c, 13.1, 7.0, "marks: lines of mercury in a table", GREY, pos="left")
    c.segment((p.u(475), 1.25), (p.u(475), 2.6), color=GREY, width=0.8, dash="dashed")
    words(c, p.u(475), 2.85, "seam", GREY)


@figure("a3-04-four-lines-four-errors", size=(FULL, 2.6), kind="graph",
        alt="Four dots with bars against a line at zero. The dots stand at minus 0.04, minus 0.13, minus 0.09 and plus 0.03 nanometres. The bars, the widths of the lines at half height, reach 0.7 and 0.9 nanometres to each side for the first two lines and 0.2 for the last two.")
def errors(c):
    page(c, FULL, 2.6)
    with (ROOT / "data/A3/mercury-lamp-open/extract/read-lines.csv").open() as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    off = [r["middle_nm"] - r["line_nm"] for r in rows]
    assert [round(v, 2) for v in off] == [-0.04, -0.13, -0.09, 0.03]
    p = Plot(c, (1.6, 1.1, 13.0, 5.8), (0, 4), (-1.2, 1.0))
    p.axes((), (-1, -0.5, 0, 0.5, 1), "", "place in the file minus line in the table, nm", bottom=False)
    p.level(0, color=INK, width=0.9, dash="solid")
    for k, (r, v) in enumerate(zip(rows, off, strict=True)):
        x, ink = k + 0.5, visible(r["line_nm"])
        a, b = p.at(x, r["half_from_nm"] - r["line_nm"]), p.at(x, r["half_to_nm"] - r["line_nm"])
        c.segment(a, b, color=tint(ink, 0.45), width=7)
        c.point(p.at(x, v), color=INK, r=2.6)
        words(c, a[0] + 0.3, p.v(0) + (0.3 if v > 0 else -0.35 if k == 0 else -0.42), ("$-$" if v < 0 else "+") + f"{abs(v):.2f}", pos="right")
        words(c, a[0], 0.65, f"{r['line_nm']:.2f} nm", ink)


@figure("a3-04-check-page-of-data", size=(NARROW, 2.75), kind="drawing",
        alt="An invented page of data for a model instrument. Range 325 to 1000 nm. Bandwidth 5 nm. Error of the wavelength 1 nm. Step between two points 0.1 nm. Stray light less than 0.5 percent. Display up to an absorbance of 3.0. Light source lamp with a tungsten wire.")
def sheet(c):
    page(c, NARROW, 2.75)
    card(c, 0.7, 0.35, 11.4, 6.65, INK)
    words(c, 1.1, 6.15, r"\textbf{Model instrument M1}", pos="right")
    rows = (("Range", "325 to 1,000 nm"), ("Bandwidth", "5 nm"), ("Error of the wavelength", "± 1 nm"), ("Step between two points", "0.1 nm"),
            ("Stray light", "less than 0.5 percent"), ("Display", "absorbance up to 3.0"), ("Lamp", "a hot tungsten wire"))
    for k, (a, b) in enumerate(rows):
        y = 5.3 - 0.72 * k
        c.segment((1.1, y + 0.36), (11.0, y + 0.36), color=tint(GREY, 0.6), width=0.6)
        words(c, 1.1, y, a, pos="right")
        words(c, 6.4, y, b, ANALYTE, pos="right")
