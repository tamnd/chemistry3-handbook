"""A3, Chapter 4, Section 3: a line as a picture of the slit, two lines or one, a band through a slit, and light or detail."""

from _a3_04 import (
    ANALYTE,
    DISTURB,
    FULL,
    GREY,
    INK,
    MERCURY,
    PART,
    Plot,
    band,
    box_line,
    figure,
    model,
    np,
    page,
    per_mm,
    rect,
    through,
    tint,
    visible,
    words,
)


def gap(c, x, y, w, h=0.9):
    """Two cards with the slit between them, w wide."""
    ink = PART["selector"]
    rect(c, x - 1.0, y, x - w / 2, y + h, tint(ink, 0.55))
    rect(c, x + w / 2, y, x + 1.0, y + h, tint(ink, 0.55))


def lines(p, at, slit, ink, scale=1.0, **kw):
    x, y = box_line(at, slit, sum(at) / len(at))
    top = max(y) if scale is None else scale
    y = [v / top for v in y]
    p.c.polygon([p.at(a, b) for a, b in zip(x, y, strict=True)], fill=tint(ink, 0.75), color=None)
    p.points([p.xs[0], *x, p.xs[1]], [0, *y, 0], ink, 1.6, **kw)


@figure("a3-04-slit-makes-the-line", size=(FULL, 2.7), kind="graph",
        alt="Three slits of 0.2, 0.5 and 1 millimetre, and under each the green line that it makes. The lines are fields with straight sides, 1.2, 3.0 and 5.9 nanometres wide, all with their middle at 546 nanometres and all equally high.")
def makes(c):
    page(c, FULL, 2.7)
    k = MERCURY[1]
    for j, (s, w) in enumerate(((0.2, 1.2), (0.5, 3.0), (1, 5.9))):
        assert round(s * per_mm(k), 1) == w
        x = 0.7 + 4.35 * j
        p = Plot(c, (x, 1.25, x + 3.7, 4.1), (540, 552), (0, 1.2))
        lines(p, (k,), s, visible(k))
        p.axes((540, 544, 548, 552), (), "nm", "light in 1 nm" if j == 0 else "")
        gap(c, x + 1.85, 5.25, s)
        words(c, x + 1.85, 6.5, f"slit {s:g} mm")
        words(c, x + 3.65, 3.85, f"{w} nm", visible(k), pos="left")


@figure("a3-04-how-wide-a-slit", size=(FULL, 2.45), kind="graph",
        alt="The yellow pair at 577.0 and 579.1 nanometres through three slits. At 0.2 millimetres there are two separate fields. At 0.4 millimetres they touch, and a small piece in the middle is twice as high. At 0.8 millimetres they are one broad field with a high middle.")
def wide(c):
    page(c, FULL, 2.45)
    pair, mid = MERCURY[2:], sum(MERCURY[2:]) / 2
    for j, (s, w) in enumerate(((0.2, 1.17), (0.4, 2.34), (0.8, 4.68))):
        assert abs(s * per_mm(mid) - w) < 0.006
        x = 0.7 + 4.35 * j
        p = Plot(c, (x, 1.25, x + 3.7, 4.75), (572, 584), (0, 2.2))
        lines(p, pair, s, visible(mid))
        p.axes((572, 576, 580, 584), (), "nm", "light in 1 nm" if j == 0 else "")
        words(c, x + 1.85, 5.75, f"slit {s:g} mm")


@figure("a3-04-check-one-line-or-two", size=(FULL, 2.35), kind="graph",
        alt="Three curves A, B and C of the same two lines, all equally high. A is a broad field with a high part in the middle that is a third as wide as the whole. B is one very broad field, and its high part takes nearly half of it. C has two separate narrow fields.")
def which(c):
    page(c, FULL, 2.35)
    pair, mid = MERCURY[2:], sum(MERCURY[2:]) / 2
    for j, (s, w) in enumerate(((0.5, 2.9), (1, 5.8), (0.15, 0.9))):
        assert abs(s * per_mm(mid) - w) < 0.06
        x = 0.7 + 4.35 * j
        p = Plot(c, (x, 1.25, x + 3.7, 4.5), (570, 586), (0, 1.15))
        lines(p, pair, s, visible(mid), scale=None)
        p.axes((570, 575, 580, 585), (), "nm", "light, highest point 1" if j == 0 else "")
        words(c, x + 1.85, 5.5, rf"\textbf{{{'ABC'[j]}}}")
    model(c, 13.3, 5.5)


@figure("a3-04-band-through-a-slit", size=(FULL, 2.8), kind="graph",
        alt="Absorbance from 460 to 540 nanometres. With a bandwidth of 1 nanometre the band has a top of 1.00 at 500 nanometres and is 20 nanometres wide at half of its height. With 5 nanometres the top is 0.97. With 20 nanometres the top is 0.61 and the feet are broader.")
def seen(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.2, 1.25, 10.3, 6.2), (460, 540), (0, 1.1))
    nm = np.linspace(460, 540, 161)
    for w, ink, dash, wide in ((1, INK, "solid", 2.2), (5, ANALYTE, "dashed", 2.0), (20, DISTURB, "solid", 2.0)):
        y = through(nm, 500, 20, w)
        p.points(nm, y, ink, wide, dash=dash)
    assert abs(float(band(510, 500, 20)) - 0.5) < 1e-9
    p.axes(range(460, 541, 20), (0, 0.2, 0.4, 0.6, 0.8, 1.0), "wavelength, nm", "absorbance")
    p.level(0.5, 490, 510, INK, 0.8, "dotted")
    words(c, 10.0, 5.75, "bandwidth", GREY, pos="right")
    for y, t, ink in ((5.2, "1 nm: top 1.00", INK), (4.65, "5 nm: top 0.97", ANALYTE), (4.1, "20 nm: top 0.61", DISTURB)):
        words(c, 10.0, y, t, ink, pos="right")
    model(c, 13.3, 6.75)


@figure("a3-04-light-or-detail", size=(FULL, 2.7), kind="graph",
        alt="Error of an absorbance of 1 against the bandwidth from 0.3 to 5 nanometres. The error from too little light falls from 0.03 at a third of a nanometre to 0.002 at 5. The top of the band is too low by 0.001 at 1 nanometre and by 0.029 at 5. The two curves cross near 2 nanometres, at 0.005.")
def price(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.25, 12.9, 6.0), (0, 5), (0, 0.032))
    w = np.linspace(0.32, 5, 80)
    shake = 0.4343 / np.sqrt(2000 * w**2)
    low = 1 - np.array([float(through(500, 500, 20, v)[0]) for v in w])
    assert abs(0.4343 / np.sqrt(2000) - 0.0097) < 5e-5 and abs(1 - float(through(500, 500, 20, 2)[0]) - 0.0046) < 1e-4
    cross = float(w[np.argmin(np.abs(shake - low))])
    assert 1.9 < cross < 2.2, cross
    p.points(w, shake, DISTURB, 2.0, dash="dashed")
    p.points(w, low, ANALYTE, 2.0)
    p.axes(range(6), (0, 0.01, 0.02, 0.03), "bandwidth, nm", "error of an absorbance of 1")
    p.upright(cross, 0, 0.0145, GREY)
    p.text(cross, 0.0165, "equal near 2 nm", GREY)
    p.text(0.62, 0.0255, "too little light", DISTURB, pos="right")
    p.text(4.35, 0.0255, "the top is too low", ANALYTE, pos="left")
    model(c, 13.3, 6.55)
