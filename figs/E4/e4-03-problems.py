"""E4, Chapter 3: the pictures of the exercises and of the summary. The radii are those of data/E4/ion-radii, and the row of spots is
invented (data/E4/made-up-samples, zoned-feldspar.csv)."""

from _e4_gst import (
    BACK,
    FILL,
    FULL,
    GARNET,
    GREY,
    INK,
    ION,
    KFELDSPAR,
    LABEL,
    MARK,
    MELT,
    OLIVINE,
    PALE,
    PLAGIOCLASE,
    W,
    Plot,
    around,
    ball,
    bold,
    card,
    figure,
    lines,
    page,
    radii,
    rect,
    sign,
    table,
    tint,
    way,
    words,
)

COLOURS = "real"


@figure("e4-03-problem-seven-ions", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Upper row: three seats as dashed circles, olivine with 6 neighbours and 72 pm, garnet with 8 neighbours and 89 pm, plagioclase with 8 neighbours and 112 pm. Lower row: seven ions at the same scale with their radii for 6 and 8 neighbours. Ni 69 and none, Co 74.5 and 90, Mn 83 and 96, Ca 100 and 112, Sr 118 and 126, Ba 135 and 142, Na 102 and 118.")
def seven_ions(c):
    """E4, Chapter 3, fig:gst-problem-seven."""
    page(c, FULL, 2.75)
    six, eight, s = radii(6), radii(8), 165.0
    for x, name, n, r, color in ((2.2, "olivine", 6, six["Mg", 2], OLIVINE), (6.73, "garnet", 8, eight["Mg", 2], GARNET), (11.2, "plagioclase", 8, eight["Ca", 2], PLAGIOCLASE)):
        c.circle((x, 5.65), r / s, color=color, width=1.8, dash="dashed", fill="white", layer=FILL)
        words(c, x, 5.65, f"{r:g}")
        bold(c, x, 6.6, name)
        words(c, x, 4.6, f"{n} neighbours", color=GREY)
    c.segment((0.2, 4.15), (W - 0.2, 4.15), color=PALE, width=0.8)
    guests = (("Ni", 2), ("Co", 2), ("Mn", 2), ("Ca", 2), ("Sr", 2), ("Ba", 2), ("Na", 1))
    paint = {"Co": "#0891B2", "Mn": "#9F1239", "Sr": "#4338CA"}
    x = 0.2
    gap = (W - 0.4 - sum(2 * six[g] / s for g in guests)) / 6
    for g in guests:
        r = six[g] / s
        x += r
        ball(c, x, 2.35, r, paint.get(g[0], ION.get(g[0])), k=0.75)
        words(c, x, 3.65, sign(*g))
        words(c, x, 2.35, f"{six[g]:g}")
        words(c, x, 1.05, f"{eight[g]:g}" if g in eight else "none")
        x += r + gap
    words(c, 0.2, 0.35, "in the circle: radius with 6 neighbours, below it: with 8, in pm", pos="right", color=GREY)


@figure("e4-03-problem-seat-of-potassium", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="The seat of potassium in a feldspar as a dashed circle of 151 pm, and six ions at the same scale with eight neighbours: Rb 161, Cs 174, Na 118, Ba 142, Pb 129 and Sr 126 pm.")
def seat_of_potassium(c):
    """E4, Chapter 3, fig:gst-problem-potassium."""
    page(c, FULL, 2.2)
    size, s = radii(8), 178.0
    x, y, r = 1.45, 2.55, size["K", 1] / s
    c.circle((x, y), r, color=INK, width=1.8, dash="dashed", fill=tint(KFELDSPAR, 0.55), layer=FILL)
    words(c, x, y, "151")
    words(c, x, 4.9, "the seat of")
    words(c, x, 4.42, "potassium")
    c.segment((2.95, 0.9), (2.95, 5.2), color=PALE, width=0.8)
    guests = (("Rb", 1), ("Cs", 1), ("Na", 1), ("Ba", 2), ("Pb", 2), ("Sr", 2))
    assert [size[g] for g in guests] == [161, 174, 118, 142, 129, 126] and size["K", 1] == 151
    paint = {"Rb": "#0E7490", "Cs": "#9333EA", "Pb": "#475569", "Sr": "#4338CA"}
    x, end = 3.25, W - 0.1
    gap = (end - x - sum(2 * size[g] / s for g in guests)) / 5
    for g in guests:
        r = size[g] / s
        x += r
        ball(c, x, y, r, paint.get(g[0], ION.get(g[0])), k=0.78)
        words(c, x, y, f"{size[g]:g}")
        words(c, x, 4.42, sign(*g))
        x += r + gap
    words(c, W - 0.1, 0.45, "radii with eight neighbours, in pm, one scale", pos="left", color=GREY)


@figure("e4-03-problem-a-row-of-spots", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Above, half a feldspar crystal from its middle on the left to its rim on the right, with rings and six numbered spots. Below, two rows of open rings against the distance in micrometres: calcium oxide 14.8, 14.2, 13.2, 15.1, 13.6 and 9.4 percent, and sodium oxide 3.2, 3.5, 4.1, 2.9, 3.9 and 6.3 percent. Invented numbers.")
def row_of_spots(c):
    """E4, Chapter 3, fig:gst-problem-spots."""
    page(c, FULL, 3.1)
    rows = [(float(r["from_middle_um"]), float(r["CaO_percent"]), float(r["Na2O_percent"])) for r in table("made-up-samples", "zoned-feldspar.csv")]
    assert [r[0] for r in rows] == [60, 150, 240, 290, 360, 450] and rows[3][1] > rows[2][1]
    p = Plot(c, (1.0, 1.1, 11.3, 4.75), (0, 500), (0, 18))
    x0 = p.at(0, 0)[0]
    mid, half = 6.45, 0.85                                       # the strip of the crystal
    for edge, shade in ((500, 0.9), (400, 0.75), (265, 0.6), (190, 0.82), (105, 0.7)):
        x = p.at(edge, 0)[0]
        h = half * (0.45 + 0.55 * edge / 500)
        c.polygon([(x0, mid - h), (x - 0.35, mid - h), (x, mid - h + 0.35), (x, mid + h - 0.35), (x - 0.35, mid + h), (x0, mid + h)], fill=tint(PLAGIOCLASE, shade), color=PLAGIOCLASE if edge < 500 else INK, width=0.8 if edge < 500 else 1.3, layer=FILL)
    for k, (d, _, _) in enumerate(rows):
        x = p.at(d, 0)[0]
        c.circle((x, mid), 0.09, color=INK, fill="white", width=1.2, layer=MARK)
        words(c, x, mid - 0.42, str(k + 1))
    words(c, x0 - 0.15, mid, "middle", pos="left", size="footnotesize")
    words(c, p.at(500, 0)[0] + 0.2, mid, "rim, then melt", pos="right")
    d, ca, na = zip(*rows, strict=True)
    p.points(d, ca, color="#1D4ED8", width=0.7, dash="dotted")
    p.points(d, na, color="#A16207", width=0.7, dash="dotted")
    p.rings(d, ca, color="#1D4ED8")
    p.rings(d, na, color="#A16207")
    p.axes((0, 100, 200, 300, 400, 500), (0, 5, 10, 15), "distance from the middle, µm", "percent by mass, invented")
    words(c, *p.at(465, 10.2), "CaO", pos="right", color="#1D4ED8")
    words(c, *p.at(465, 5.6), "Na$_2$O", pos="right", color="#A16207")


@figure("e4-03-summary-seats-and-guests", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A map of the chapter. On the left a guest ion comes from the melt. It meets three questions in a row: does the size fit, does the charge fit, and who pays. With a yes it goes on into a seat of the frame on the right. With a no it goes back down into the melt.")
def seats_and_guests(c):
    """E4, Chapter 3, fig:gst-summary."""
    page(c, FULL, 2.6)
    rect(c, 0, 0, W, 1.75, color=None, fill=tint(MELT, 0.8), layer=BACK)
    words(c, W - 0.25, 0.4, "in the melt: what was refused", pos="left")
    y = 4.3
    ball(c, 0.68, y, 0.5, ION["Ca"], "guest", k=0.8, size="footnotesize")
    heads = (("Does the", "size fit?", "up to 15 percent"), ("Does the", "charge fit?", "the sum is zero"), ("Who pays?", "", "a second exchange"))
    left, step, wide = 1.65, 3.15, 2.62
    for k, (a, b, below) in enumerate(heads):
        x = left + step * k
        m = x + wide / 2
        card(c, x, y - 1.1, x + wide, y + 1.1, color=INK, fill="white")
        words(c, m, y + (0.65 if b else 0.4), a)
        if b:
            words(c, m, y + 0.18, b)
        words(c, m, y - 0.68, below, color=GREY)
        way(c, (x - 0.5 if k else 1.2, y), (x - 0.04, y))
    x1, x2, x3 = (left + step * k + wide / 2 for k in range(3))
    words(c, left + step - 0.27, y + 0.35, "yes")
    words(c, left + 2 * step - 0.27, y + 0.35, "no")
    for x, text in ((x1, "no"), (x3, "nobody")):
        way(c, (x, y - 1.12), (x, 1.8), color=MELT, width=1.6)
        words(c, x + 0.2, 2.55, text, pos="right")
    ball(c, x1, 0.95, 0.5, ION["Ba"], "Ba", k=0.6, layer=MARK)
    seat, o, px = 0.4, 0.42, 12.15
    c.path([(x2, y + 1.12), (x2, 6.3), (px, 6.3), (px, y + 1.5)], color=OLIVINE, width=1.4)   # yes: over the third question
    way(c, (px, y + 1.55), (px, y + 1.28), color=OLIVINE)
    words(c, x2 + 0.2, 5.95, "yes", pos="right")
    way(c, (left + 2 * step + wide + 0.04, y), (px - seat - 2 * o - 0.03, y), color=OLIVINE)
    around(c, px, y, seat, o, n=6, turn=30)
    ball(c, px, y, seat, OLIVINE, "seat", k=0.6, size="footnotesize", layer=LABEL)
    lines(c, px, 2.75, ["it stays", "in the frame"], pos="center", step=0.45)
