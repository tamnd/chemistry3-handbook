"""E4, Chapter 3: a formula as rows of seats, the radii of fourteen ions, the rule of 15 percent, and iron for magnesium. The radii are those of
data/E4/ion-radii/extract/radii.csv."""

from _e4_gst import (
    BACK,
    FILL,
    FULL,
    GREY,
    INK,
    ION,
    MARK,
    OLIVINE,
    PALE,
    W,
    Plot,
    ball,
    bold,
    card,
    figure,
    lines,
    np,
    number,
    page,
    radii,
    rect,
    sign,
    tint,
    words,
)

COLOURS = "real"


@figure("e4-03-a-formula-with-seats", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Two rows of seats. The upper row has twenty seats, 18 with magnesium and 2 with iron at places that chance has chosen. The lower row has ten seats, all with silicon. Below stand the formula Mg1.8Fe0.2SiO4 and the sign Fo90.")
def formula_with_seats(c):
    """E4, Chapter 3, fig:gst-seats."""
    page(c, FULL, 2.3)
    iron = set(np.random.default_rng(4).choice(20, 2, replace=False).tolist())
    step = 0.655
    words(c, 0.1, 5.4, "seats among six oxygens: 20", pos="right")
    for k in range(20):
        x, name = 0.43 + step * k, "Fe" if k in iron else "Mg"
        rect(c, x - 0.31, 4.27, x + 0.31, 4.93, color=GREY, fill="white", width=0.8, layer=BACK)
        c.circle((x, 4.6), 0.27 if name == "Fe" else 0.25, color=ION[name], fill=tint(ION[name], 0.15 if name == "Fe" else 0.62), width=1.0, layer=FILL)
    words(c, 0.1, 3.45, "seats among four oxygens: 10", pos="right")
    for k in range(10):
        x = 0.43 + step * k
        rect(c, x - 0.31, 2.32, x + 0.31, 2.98, color=GREY, fill="white", width=0.8, layer=BACK)
        c.circle((x, 2.65), 0.13, color=ION["Si"], fill=ION["Si"], width=1.0, layer=FILL)
    n = len(iron)
    assert (20 - n, n) == (18, 2) and round(100 * (20 - n) / 20) == 90
    for x, name, text, r, k in ((7.75, "Mg", "magnesium, 18", 0.25, 0.62), (7.75, "Fe", "iron, 2", 0.27, 0.15), (10.9, "Si", "silicon, 10", 0.13, 0)):
        y = 3.05 if name == "Mg" or name == "Si" else 2.4
        c.circle((x, y), r, color=ION[name], fill=tint(ION[name], k), width=1.0, layer=FILL)
        words(c, x + 0.4, y, text, pos="right")
    rect(c, 0.1, 0.2, W - 0.1, 1.65, color=PALE, fill="#F9FAFB", width=0.8, layer=BACK)
    words(c, 3.4, 1.15, "for four oxygens:")
    c.label((3.4, 0.62), r"\mathrm{Mg_{1.8}Fe_{0.2}Si_1O_4}", pos="center")
    words(c, 9.6, 1.15, "share of magnesium in the larger seats:")
    c.label((9.6, 0.62), r"100\times 18/20 = 90, \ \ \mathrm{Fo90}", pos="center")


@figure("e4-03-radii-on-a-line", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Fourteen ions as circles at one scale. Upper row, charge 2+: nickel 69, magnesium 72, iron 78, manganese 83, calcium 100, strontium 118, barium 135 pm. Lower row: silicon 40, aluminium 53.5, chromium 61.5, iron 3+ 64.5, lithium 76, sodium 102, potassium 138. An oxygen ring of 140 pm stands in the lower corner.")
def radii_on_a_line(c):
    """E4, Chapter 3, fig:gst-radii."""
    page(c, FULL, 2.9)
    size = radii(6)
    s = 135.0                                                 # pm in a centimetre
    rows = ((5.25, (("Ni", 2), ("Mg", 2), ("Fe", 2), ("Mn", 2), ("Ca", 2), ("Sr", 2), ("Ba", 2))),
            (2.05, (("Si", 4), ("Al", 3), ("Cr", 3), ("Fe", 3), ("Li", 1), ("Na", 1), ("K", 1))))
    assert sum(len(r) for _, r in rows) == 14
    for y, row in rows:
        x = 0.25
        for ion in row:
            r = size[ion] / s
            x += max(r, 0.36)
            ball(c, x, y, r, ION.get(ion[0], "#475569"), k=0.7)
            words(c, x, y + 1.28, sign(*ion))
            words(c, x, y - 1.25, f"{size[ion]:g}")
            x += max(r, 0.36) + 0.24
    r = size["O", -2] / s
    c.circle((11.9, 2.05), r, color=GREY, width=1.6, layer=MARK)
    words(c, 11.9, 2.05, "oxygen")
    words(c, 11.9, 3.33, sign("O", -2))
    words(c, 11.9, 0.8, f"{size['O', -2]:g}")
    c.segment((10.0, 0.2), (10.0 + 200 / s, 0.2), color=INK, width=1.6)
    words(c, 10.2 + 200 / s, 0.2, "200 pm", pos="right")
    words(c, 0.1, 0.2, "all radii in pm, with six neighbours", pos="right", color=GREY)


@figure("e4-03-fifteen-percent", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Bars of the misfit of nine ions in the seat of magnesium, in percent: nickel minus 4, copper 1, zinc 3, cobalt 3, iron 8, manganese 15, cadmium 32, calcium 39, barium 88. A band from minus 15 to 15 holds the first six.")
def fifteen(c):
    """E4, Chapter 3, fig:gst-fifteen."""
    page(c, FULL, 2.7)
    size = radii(6)
    ions = ("Ni", "Cu", "Zn", "Co", "Fe", "Mn", "Cd", "Ca", "Ba")
    misfit = [100 * (size[i, 2] / size["Mg", 2] - 1) for i in ions]
    assert [round(m) for m in misfit] == [-4, 1, 3, 3, 8, 15, 32, 39, 88]
    p = Plot(c, (1.35, 0.95, 13.2, 6.05), (0, 9), (-20, 100))
    a, b = p.at(0, -15), p.at(9, 15)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(OLIVINE, 0.8), color=None, layer=BACK)
    p.axes((), (-15, 0, 15, 50, 100), "", "misfit in the seat of magnesium, percent", zero=True, bottom=False)
    for k, (i, m) in enumerate(zip(ions, misfit, strict=True)):
        x0, x1 = p.at(k + 0.27, 0)[0], p.at(k + 0.73, 0)[0]
        rect(c, x0, p.at(0, 0)[1], x1, p.at(0, m)[1], color=INK, fill=tint(OLIVINE if abs(m) < 15.5 else "#7C3AED", 0.35), width=0.9)
        words(c, (x0 + x1) / 2, p.at(0, max(m, 0))[1] + 0.27, number(round(m)) if m < 0 else f"+{m:.0f}")
        words(c, (x0 + x1) / 2, 0.5, sign(i, 2))
    p.text(8.95, 24, "", pos="left")
    words(c, 13.2, p.at(0, -10)[1], "the rule of thumb: 15 percent", pos="left", color=GREY)


@figure("e4-03-iron-for-magnesium", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Three grids of forty seats in the same frame. In the first 4 seats hold iron and 36 magnesium, in the second 18 and 22, in the third 32 and 8. The places of the iron ions come from chance.")
def iron_for_magnesium(c):
    """E4, Chapter 3, fig:gst-iron."""
    page(c, FULL, 2.6)
    rng = np.random.default_rng(12)
    for j, n in enumerate((4, 18, 32)):
        x0 = 0.1 + 4.52 * j
        card(c, x0, 1.6, x0 + 4.2, 6.35, color=GREY, fill="white")
        guests = set(rng.choice(40, n, replace=False).tolist())
        for k in range(40):
            x, y = x0 + 0.42 + 0.48 * (k % 8), 6.0 - 0.92 * (k // 8)
            name = "Fe" if k in guests else "Mg"
            c.circle((x, y), 0.217 if name == "Fe" else 0.2, color=ION[name], fill=tint(ION[name], 0.15 if name == "Fe" else 0.62), width=0.9, layer=FILL)
            if k % 2 == 0:                                   # the frame: silicon in its four oxygens, the same each time
                c.circle((x + 0.24, y - 0.46), 0.07, color=ION["Si"], fill=ION["Si"], width=0.5, layer=FILL)
        bold(c, x0 + 2.1, 1.15, f"Fo{round(100 * (40 - n) / 40)}")
        words(c, x0 + 2.1, 0.7, f"{n} of 40 seats with iron")
    for x, name, text, k in ((0.3, "Mg", "magnesium", 0.62), (3.0, "Fe", "iron", 0.15), (4.7, "Si", "silicon", 0)):
        c.circle((x, 0.18), 0.07 if name == "Si" else 0.14, color=ION[name], fill=tint(ION[name], k), width=0.9, layer=FILL)
        words(c, x + 0.25, 0.18, text, pos="right", color=GREY)
    words(c, W - 0.1, 0.18, "places by chance, simulated", pos="left", color=GREY)


@figure("e4-03-check-who-may-sit", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="A dashed seat of 72 pm for magnesium 2+ and four ions at the same scale: cobalt 2+ with 74.5 pm, zirconium 4+ with 72 pm, strontium 2+ with 118 pm and cadmium 2+ with 95 pm.")
def who_may_sit(c):
    """E4, Chapter 3, fig:gst-who-may-sit."""
    page(c, FULL, 1.6)
    size = radii(6)
    s = 110.0
    c.circle((1.6, 2.3), size["Mg", 2] / s, color=INK, width=1.4, dash="dashed", layer=MARK)
    lines(c, 1.6, 0.8, ["the seat of " + sign("Mg", 2), "72"], pos="center")
    c.segment((3.4, 0.2), (3.4, 3.8), color=PALE, width=0.8)
    guests = (("Co", 2, size["Co", 2]), ("Zr", 4, 72.0), ("Sr", 2, size["Sr", 2]), ("Cd", 2, size["Cd", 2]))
    for x, (name, z, r) in zip((4.8, 7.0, 9.5, 12.0), guests, strict=True):
        ball(c, x, 2.3, r / s, "#475569", sign(name, z), k=0.75)
        words(c, x, 0.8, f"{r:g}")
    words(c, 8.4, 0.3, "radii in pm, with six neighbours", color=GREY)
