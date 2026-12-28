"""Figures of P9 Chapter 13, the opening and Section 1: a plate and a chip, six tools, the grain of silver bromide."""

from _p9_lgt import (
    BAD,
    CABBAGE,
    ELECTRON,
    FILL,
    FINE,
    FULL,
    GLOW,
    GREY,
    INK,
    ION,
    STAR,
    Plot,
    bold,
    disc,
    figure,
    grid,
    hue,
    np,
    page,
    three,
    tint,
    wavy,
    words,
)


@figure("p9-13-opening-plate-and-chip", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Left: a silver plate in a frame. On it an empty street between two rows of houses with trees, and in the lower left corner two tiny people, one with a foot on a box. Right: a square chip with fine parallel lines and blocks of lines, and a small bar beside it for 100 nanometres.")
def opening(c):
    """P9, Chapter 13, fig:lgt-opening."""
    page(c, FULL, 2.9)
    c.polygon([(0.2, 0.95), (6.4, 0.95), (6.4, 6.9), (0.2, 6.9)], fill="#8A8378", color=INK, width=1.6, layer=FILL)
    c.polygon([(0.5, 1.25), (6.1, 1.25), (6.1, 6.6), (0.5, 6.6)], fill="#D9D5CC", color=INK, width=0.8, layer=FILL)
    c.polygon([(0.5, 1.25), (6.1, 1.25), (4.05, 4.3), (3.75, 4.3)], fill="#C3BEB3", color=None, layer=FILL)
    for side, xs in ((1, (0.5, 1.5, 2.4, 3.1, 3.75)), (-1, (6.1, 5.5, 4.95, 4.45, 4.05))):
        for k in range(4):
            a, b = xs[k], xs[k + 1]
            la, lb = 1.25 + 3.05 * k / 4, 1.25 + 3.05 * (k + 1) / 4
            ha, hb = 6.35 - 0.42 * k, 6.35 - 0.42 * (k + 1)
            low = (max(la, 2.6), max(lb, 2.6)) if side == 1 else (la, lb)
            c.polygon([(a, low[0]), (b, low[1]), (b, hb - 0.12 * (k % 2)), (a, ha - 0.12 * (k % 2))], fill=("#A8A296", "#9A9488")[k % 2], color="#6B665C", width=0.5, layer=FILL)
            for i in range(3):
                for j in range(2):
                    x = a + (b - a) * (0.3 + 0.4 * j)
                    y = low[0] + (ha - low[0]) * (0.35 + 0.2 * i)
                    c.segment((x, y), (x, y + 0.24 - 0.04 * k), color="#5A554C", width=1.5 - 0.25 * k)
    for k in range(5):
        x, y, r = 1.35 + 0.5 * k, 2.35 + 0.42 * k, 0.3 - 0.04 * k
        c.segment((x, y - 0.75 + 0.1 * k), (x, y), color="#5A554C", width=1.0)
        c.circle((x, y), r, fill="#7D776B", color="#5A554C", width=0.5)
    for x, lean in ((1.95, 0), (2.22, 0.1)):
        c.circle((x + lean * 0.4, 2.02 - 1.2 * lean), 0.06, fill=INK, color=INK)
        c.segment((x, 1.65), (x + lean * 0.4, 1.96 - 1.2 * lean), color=INK, width=1.8)
    c.segment((1.95, 1.65), (1.9, 1.42), color=INK, width=1.2)
    c.segment((1.95, 1.65), (2.12, 1.52), color=INK, width=1.2)
    words(c, 3.3, 0.45, "a silver plate, about 1838")
    c.polygon([(7.1, 0.95), (13.05, 0.95), (13.05, 6.9), (7.1, 6.9)], fill="#1F3A4D", color=INK, width=1.4, layer=FILL)
    for i in range(22):
        c.segment((7.4 + 0.12 * i, 3.9), (7.4 + 0.12 * i, 6.6), color="#9CC3D9", width=1.4)
    for i in range(20):
        c.segment((10.4, 4.1 + 0.13 * i), (12.75, 4.1 + 0.13 * i), color="#E0B66B", width=1.5)
    for i in range(18):
        a = 0.5 * (i % 4)
        c.segment((7.4 + a, 1.25 + 0.13 * i), (12.75 - 0.35 * ((i * 3) % 5), 1.25 + 0.13 * i), color="#9CC3D9", width=1.4)
    words(c, 10.05, 0.45, "lines on a chip, today, magnified")


@figure("p9-13-one-question-six-tools", size=(FULL, 3.35), aspect="auto", kind="drawing",
        alt="A table with four columns. Photograph: a crystal of silver bromide, an electron makes an atom of silver, the bath, about a billion times. Chip: a substance in the layer, an acid is born, the acid is a catalyst. Fading: the dye, a bond is cut, nothing. Synthesis: a catalyst with a colour, one electron jumps, nothing. Body: a dye or a molecule of the skin, a spin turns or a ring closes, nothing or a cell that reads on. Fuel: a grain of powder, an electron and a hole, nothing.")
def six(c):
    """P9, Chapter 13, fig:lgt-six-tools."""
    page(c, FULL, 3.35)
    grid(c, (0.2, 2.5, 6.2, 9.95), 8.1, ("tool", "who takes the photon", "first step", "what makes it large"), (
        ("photograph", "a crystal of AgBr", "one atom of silver", ("the bath: about", "a billion times")),
        ("chip", "a substance in a layer", "an acid is born", "the acid cuts on and on"),
        ("print, curtain", "the dye", "a bond is cut", "nothing"),
        ("synthesis", ("a catalyst with", "a colour"), "one electron jumps", ("nothing, unless a", "chain begins")),
        ("body", ("a dye, or a molecule", "of the skin"), ("a spin turns, a ring", "closes or opens"), "one first step, no gain"),
        ("fuel", "a grain of powder", ("an electron and", "a hole"), "nothing"),
    ), 1.18, first=1.0, colors={(0, 3): STAR, (1, 3): STAR, (2, 3): GREY, (5, 3): GREY, **{(k, 0): GLOW for k in range(6)}}, gap=0.44)


def lattice(c, x0, y0, nx, ny, step, skip=()):
    """Ions of silver bromide in rows: small dark silver ions and large pale bromide ions."""
    for i in range(nx):
        for j in range(ny):
            if (i, j) in skip:
                continue
            if (i + j) % 2:
                c.circle((x0 + step * i, y0 + step * j), 0.42 * step, color=GREY, fill=tint("#A3A380", 0.55), width=0.6)
            else:
                c.circle((x0 + step * i, y0 + step * j), 0.27 * step, color=ION, fill=tint(ION, 0.35), width=0.6)


@figure("p9-13-three-views-a-grain-of-silver", size=(FULL, 3.0), aspect="auto", kind="three-views",
        alt="Three fields. What you see: a pale piece of film with holes at its edges and nothing on it. What the particles do: rows of large bromide ions and small silver ions. A photon comes from above, an electron runs to a corner of the crystal, and a loose silver ion moves to the same corner. What the levels show: a full band below, an empty band 2.5 electronvolts above it, an arrow up between them, and a wavy arrow from the empty band down to a short level for the trap.")
def views(c):
    """P9, Chapter 13, fig:lgt-grain."""
    page(c, FULL, 3.0)
    three(c, ("what you see", "what the particles do", "what the levels show"), 7.5)
    c.polygon([(0.75, 1.6), (3.75, 1.6), (3.75, 6.3), (0.75, 6.3)], fill="#E9E6DA", color=INK, width=1.0, layer=FILL)
    for k in range(8):
        for x in (0.88, 3.4):
            c.polygon([(x, 1.8 + 0.56 * k), (x + 0.22, 1.8 + 0.56 * k), (x + 0.22, 2.05 + 0.56 * k), (x, 2.05 + 0.56 * k)], fill="white", color=GREY, width=0.5, layer=FILL)
    words(c, 2.25, 0.75, "a film after the shot: pale")
    lattice(c, 5.1, 2.0, 7, 7, 0.52, skip=((6, 6), (6, 5), (5, 6)))
    c.arrow((5.4, 6.75), (6.35, 4.7), color=hue(440), width=2.0)
    words(c, 5.75, 6.55, "photon", pos="right", color=hue(440), size=FINE)
    disc(c, 6.5, 4.45, 0.17, ELECTRON, "", k=0.0)
    c.arrow((6.7, 4.6), (7.72, 5.0), color=ELECTRON, width=1.4)
    c.circle((7.98, 5.12), 0.24, color=STAR, dash="dashed", width=1.3)
    words(c, 8.2, 5.65, "trap", color=STAR, size=FINE)
    disc(c, 8.62, 3.3, 0.15, ION, "", k=0.1)
    c.arrow((8.58, 3.52), (8.1, 4.82), color=ION, width=1.4)
    words(c, 6.72, 1.25, "blue: an electron")
    words(c, 6.72, 0.7, "dark: a silver ion, loose")
    for y0, y1, k, s in ((1.5, 2.5, 0.35, "full band"), (5.3, 6.3, 0.85, "empty band")):
        c.polygon([(9.4, y0), (12.95, y0), (12.95, y1), (9.4, y1)], fill=tint(ION, k), color=ION, width=0.8, layer=FILL)
        words(c, 11.2, (y0 + y1) / 2, s, color="white" if k < 0.5 else INK)
    c.arrow((10.0, 2.5), (10.0, 5.3), color=hue(440), width=2.0)
    words(c, 10.15, 3.6, "2.5 eV", pos="right", color=hue(440))
    c.segment((11.6, 4.35), (12.8, 4.35), color=STAR, width=2.2)
    wavy(c, (12.2, 5.3), (12.2, 4.42), turns=3)
    words(c, 12.2, 3.95, "trap", color=STAR)
    words(c, 11.2, 0.75, "up with light, down without")


ROUNDS = 4


@figure("p9-13-atoms-gather", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Four fields in a row for four rounds. In each one a grain with loose silver ions and a trap at its edge. The number of silver atoms in the trap grows from one to four, and the number of loose ions falls from five to two.")
def gather(c):
    """P9, Chapter 13, fig:lgt-atoms-gather, the still picture: the state after each of the four rounds."""
    page(c, FULL, 2.55)
    loose = ((0.7, 1.3), (1.9, 0.75), (0.75, 2.6), (1.5, 1.75), (2.35, 1.55), (1.45, 3.1))
    spots = ((2.32, 3.0), (2.68, 2.72), (2.3, 2.48), (2.66, 3.24))
    for k in range(ROUNDS):
        x = 0.1 + 3.36 * k
        c.polygon([(x + 0.1, 1.25), (x + 3.05, 1.25), (x + 3.05, 5.3), (x + 0.1, 5.3)], fill=tint("#A3A380", 0.82), color=GREY, width=1.0, layer=FILL)
        for i, (u, v) in enumerate(loose):
            if i > k:
                disc(c, x + u, 1.35 + v, 0.17, ION, "+", k=0.35)
        c.circle((x + 2.49, 1.35 + 2.85), 0.6, color=STAR, dash="dashed", width=1.2)
        for u, v in spots[: k + 1]:
            c.circle((x + u, 1.35 + v), 0.2, color=INK, fill="#C9CDD3", width=1.0)
        words(c, x + 1.57, 5.75, bold(f"photon {k + 1}"), color=hue(440))
        words(c, x + 1.57, 0.75, f"{k + 1} atom" + ("s" if k else ""))
    words(c, 6.73, 0.2, "+ loose silver ion, dashed: the trap, grey: atoms of silver", size=FINE)


@figure("p9-13-gain-of-a-billion", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with a scale of powers of ten from 1 to ten billion. Four dots climb from 1 to 4 while light falls. Then a steep curve climbs in the bath to 2.6 billion and stays there. A bracket at the right says: 650 million times.")
def gain(c):
    """P9, Chapter 13, fig:lgt-gain. The end is ex:lgt-gain; the way of the curve in the bath is a sketch."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.9, 1.0, 10.6, 6.1), (0, 10), (0, 10))
    f.room(0, 4.2, hue(440), 0.9)
    f.axes(yticks=(0, 3, 6, 9), ylabel="atoms of silver in one grain", fy=lambda v: f"$10^{{{v:g}}}$")
    whole = (0.5e-6 / 577.4e-12) ** 3 * 4
    assert 2.55e9 < whole < 2.65e9
    for k in range(4):
        c.point(f.at(0.7 + 0.8 * k, np.log10(k + 1)), color=hue(440), r=2.6)
    t = np.linspace(4.9, 10, 160)
    f.points(t, np.log10(whole / (1 + (whole / 4 - 1) * np.exp(-(t - 4.9) * 7.0))), color=INK, width=2.0)
    f.points([3.1, 4.9], [np.log10(4)] * 2, color=GREY, width=1.2, dash="dashed")
    words(c, 3.7, 5.75, "light: four photons", color=hue(440))
    words(c, 6.05, 0.55, "one after the other")
    f.text(7.75, 1.1, "in the dark: the bath", color=INK)
    end = f.at(10, np.log10(whole))[1]
    low = f.at(10, np.log10(4))[1]
    c.arrow((11.0, low), (11.0, end), color=STAR, width=1.6)
    for k, s in enumerate(("650 million", "times", "without light")):
        words(c, 11.2, (low + end) / 2 + 0.5 - 0.5 * k, s, pos="right", color=STAR)


@figure("p9-13-dyes-that-lend-colour", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="Two energy maps with a common scale in electronvolts. Left, the crystal without a dye: a full band, an empty band 2.5 electronvolts higher, and a green arrow of 2.25 electronvolts that ends below the empty band, crossed out. Right, the crystal with a dye: the dye has a lower level a little above the full band and an upper level a little above the empty band. The green arrow joins the two levels of the dye, and a wavy arrow leads from the upper level into the empty band.")
def lend(c):
    """P9, Chapter 13, fig:lgt-dyes. The gap is that of silver bromide, 2.5 eV; the photon has 550 nm, 2.25 eV; the dye is a sketch."""
    page(c, FULL, 2.8)
    low, one = 1.9, 1.35                 # the top of the full band in cm, and one eV in cm
    up = low + 2.5 * one
    assert 1239.84 / 550 < 2.5
    for x, w in ((1.0, 3.6), (9.6, 3.6)):
        c.polygon([(x, low - 0.8), (x + w, low - 0.8), (x + w, low), (x, low)], fill=tint(ION, 0.35), color=ION, width=0.8, layer=FILL)
        c.polygon([(x, up), (x + w, up), (x + w, up + 0.8), (x, up + 0.8)], fill=tint(ION, 0.85), color=ION, width=0.8, layer=FILL)
        words(c, x + w / 2, low - 0.4, "full band", color="white")
        words(c, x + w / 2, up + 0.4, "empty band")
    top = low + 2.254 * one
    c.arrow((2.2, low), (2.2, top), color=hue(550), width=2.2)
    c.segment((2.0, top + 0.02), (2.4, top + 0.3), color=BAD, width=1.8)
    c.segment((2.4, top + 0.02), (2.0, top + 0.3), color=BAD, width=1.8)
    words(c, 2.4, 3.6, "2.25 eV", pos="right", color=hue(550))
    c.arrow((0.55, low), (0.55, up), color=ION, width=1.0)
    c.arrow((0.55, up), (0.55, low), color=ION, width=1.0)
    words(c, 0.7, 2.75, "2.5 eV", pos="right", color=ION, size=FINE)
    d = low + 0.42 * one
    for y in (d, d + 2.254 * one):
        c.segment((6.5, y), (8.5, y), color=CABBAGE, width=2.6)
    c.arrow((7.2, d), (7.2, d + 2.254 * one), color=hue(550), width=2.2)
    words(c, 7.35, 3.9, "2.25 eV", pos="right", color=hue(550))
    wavy(c, (8.55, d + 2.254 * one), (9.6, up + 0.3), turns=3, color=ELECTRON)
    words(c, 7.5, 6.35, "the electron goes over", color=ELECTRON)
    words(c, 7.5, 1.85, "the dye", color=CABBAGE)
    words(c, 2.8, 0.5, bold("the crystal without a dye"))
    words(c, 9.7, 0.5, bold("a dye on the crystal"))


@figure("p9-13-check-taken-or-developed", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table of four films. A: the lens was open, no bath yet. B: the lens stayed closed, then the bath. C: the lens was open, then the bath. D: the film lay in daylight before the bath, then the bath. A last column has empty fields for what one sees.")
def taken(c):
    """P9, Chapter 13, fig:lgt-check-taken."""
    page(c, FULL, 2.45)
    grid(c, (0.3, 1.7, 7.6, 10.4), 5.75, ("film", "light", "bath", "what you see"), (
        (bold("A"), "through an open lens, a moment", "not yet", ""),
        (bold("B"), "none, the lens stayed closed", "yes", ""),
        (bold("C"), "through an open lens, a moment", "yes", ""),
        (bold("D"), "lay open in daylight", "yes", ""),
    ), 1.12, first=1.05)
    for k in range(4):
        y = 5.75 - 1.05 - 1.12 * k
        c.polygon([(10.4, y - 0.36), (12.9, y - 0.36), (12.9, y + 0.36), (10.4, y + 0.36)], fill="white", color=GREY, width=0.8, dash="dashed", layer=FILL)
        words(c, 11.65, y, "?", color=GREY)


