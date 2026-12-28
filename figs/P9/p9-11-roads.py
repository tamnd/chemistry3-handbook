"""P9, Chapter 11: energies, two letters of a gene and the way back, the map of a vitamin, and two tables."""

from _p9_rcl import (
    BACK,
    BAD,
    DONE,
    FULL,
    GREY,
    INK,
    STAR,
    bond,
    card,
    figure,
    grid,
    math,
    np,
    page,
    photon,
    polar,
    star,
    tint,
    wavy,
    way,
    words,
)


@figure("p9-11-valley-over-the-mountain", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves without numbers. The lower one starts at the chain, rises to a mountain in the middle and falls to the ring, which lies a little higher than the chain. The upper one is high on both sides and has a valley over the mountain. A straight arrow marked photon goes up at the chain, a short wavy arrow goes down from the valley to the mountain, and two arrows roll down to both sides.")
def valley(c):
    """P9, Chapter 11, fig:rcl-valley."""
    page(c, FULL, 2.8)
    x = np.linspace(0, 1, 200)
    hill = np.exp(-((x - 0.5) / 0.17) ** 2)
    low = 1.35 + 0.7 * x + 1.95 * hill
    high = 5.9 - 1.45 * hill
    u = 1.7 + 9.4 * x
    c.path(list(zip(u, low, strict=True)), color=INK, width=1.6)
    c.path(list(zip(u, high, strict=True)), color=STAR, width=1.6)
    words(c, 1.5, 1.35, "chain", pos="left")
    words(c, 11.3, 2.05, "ring", pos="right")
    words(c, 11.3, 5.9, "with a star", pos="right", color=STAR)
    star(c, 13.15, 5.95)
    photon(c, (2.1, 1.5), (2.1, 5.75), 300)
    words(c, 2.3, 3.4, "a photon", pos="right")
    wavy(c, (6.4, 4.38), (6.4, 3.72), color=GREY, amp=0.07, turns=2)
    words(c, 6.4, 4.95, "valley", color=STAR)
    words(c, 6.4, 2.75, "mountain")
    way(c, (5.3, 3.35), (4.55, 2.35), color=DONE)
    way(c, (7.45, 3.5), (8.25, 2.6), color=DONE)
    words(c, 4.6, 3.05, "back", pos="left", color=DONE)
    words(c, 8.15, 3.3, "on to the ring", pos="right", color=DONE)
    words(c, 6.4, 6.75, "a sketch, not measured", color=GREY)
    c.arrow((3.9, 0.55), (9.0, 0.55), color=GREY, width=1.0)
    words(c, 6.4, 0.2, "the ends turn against each other", color=GREY)


@figure("p9-11-downhill-and-slow", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Two levels with a mountain between them. Left: two molecules of ethene at 104.9 kilojoules per mole. Right: the ring cyclobutane at 26.6. The top of the mountain is drawn with a dashed line and a question mark. An arrow down between the levels is marked 78 lower.")
def downhill(c):
    """P9, Chapter 11, fig:rcl-downhill."""
    page(c, FULL, 2.6)

    def y(e):
        return 0.55 + e * 0.025

    c.arrow((1.1, 0.35), (1.1, 6.3), color=INK, width=1.0)
    words(c, 0.25, 6.45, "heat of formation, kJ/mol", pos="right")
    for v in (0, 50, 100):
        c.segment((1.0, y(v)), (1.1, y(v)), color=INK, width=0.7)
        words(c, 0.9, y(v), str(v), pos="left")
    a, b = y(104.9), y(26.6)
    c.segment((2.0, a), (4.6, a), color=INK, width=2.2)
    c.segment((9.0, b), (11.6, b), color=INK, width=2.2)
    words(c, 3.3, a - 0.42, "two ethene")
    words(c, 3.3, a + 0.4, "104.9")
    words(c, 10.3, b - 0.42, "cyclobutane")
    words(c, 10.3, b + 0.4, "26.6")
    t = np.linspace(0, 1, 80)
    pts = [(4.6 + 4.4 * s, a + (b - a) * s * s * (3 - 2 * s) + 2.75 * math.sin(math.pi * s) ** 2) for s in t]
    c.path(pts[:22], color=GREY, width=1.4)
    c.path(pts[21:57], color=GREY, width=1.4, dash="dashed")
    c.path(pts[56:], color=GREY, width=1.4)
    words(c, 6.9, 5.7, "how high? we do not know", color=GREY)
    c.segment((11.8, a), (13.0, a), color=GREY, width=0.7, dash="dashed")
    way(c, (12.4, a), (12.4, b), color=DONE)
    words(c, 12.25, (a + b) / 2, "78 lower", pos="left", color=DONE)


def thymine(c, x, y, left=True, joined=False, s=0.78):
    """Thymine flat, with the atoms C5 (above) and C6 (below) on the side of the partner. Returns the places of C5 and C6."""
    f = 1 if left else -1

    def at(a, r=s, px=x, py=y):
        q = polar(0, 0, r, a)
        return px + f * q[0], py + q[1]

    p = {n: at(a) for n, a in (("C4", 90), ("C5", 30), ("C6", 330), ("N1", 270), ("C2", 210), ("N3", 150))}

    def cut(m, n):
        """The bond from m to n, shorter at a nitrogen atom."""
        (x0, y0), (x1, y1) = p[m], p[n]
        i, j = (0.27 if m[0] == "N" else 0), (0.27 if n[0] == "N" else 0)
        return (x0 + i * (x1 - x0), y0 + i * (y1 - y0)), (x1 - j * (x1 - x0), y1 - j * (y1 - y0))

    for m, n in (("C4", "C5"), ("C6", "N1"), ("N1", "C2"), ("C2", "N3"), ("N3", "C4")):
        bond(c, *cut(m, n))
    bond(c, p["C5"], p["C6"], double=0 if joined else -f)
    words(c, *p["N1"], "N")
    words(c, *p["N3"], "NH" if not left else "HN")
    for n, a in (("C4", 90), ("C2", 210)):
        q = at(a, 0.62, *p[n])
        bond(c, p[n], q, double=1, off=0.09)
        words(c, *at(a, 0.84, *p[n]), "O")
    q = at(68, 0.6, *p["C5"])
    bond(c, p["C5"], q)
    c.circle(q, 0.13, color=INK, fill=INK, width=0.5)
    bond(c, (p["N1"][0], p["N1"][1] - 0.2), (p["N1"][0], p["N1"][1] - 0.62))
    words(c, p["N1"][0], p["N1"][1] - 0.85, "R")
    return p["C5"], p["C6"]


@figure("p9-11-thymine-on-thymine", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Left: two molecules of thymine drawn flat side by side, each with a double bond between C5 and C6, and two dashed lines from C5 to C5 and from C6 to C6. An arrow marked with a photon. Right: the same two, joined by two bonds, so that a ring of four carbon atoms stands between them.")
def thymines(c):
    """P9, Chapter 11, fig:rcl-thymine."""
    page(c, FULL, 2.3)
    y = 3.0
    a = thymine(c, 1.95, y, True)
    b = thymine(c, 4.7, y, False)
    for p, q, n in zip(a, b, ("C5", "C6"), strict=True):
        c.segment((p[0] + 0.1, p[1]), (q[0] - 0.1, q[1]), color=DONE, width=1.4, dash="dashed")
        words(c, (p[0] + q[0]) / 2, p[1] + (0.28 if n == "C5" else -0.28), n, color=DONE)
    way(c, (6.35, y), (7.35, y))
    photon(c, (6.3, y + 1.15), (6.75, y + 0.3), 260)
    words(c, 6.85, y + 1.4, "a photon")
    a = thymine(c, 9.35, y, True, True)
    b = thymine(c, 11.72, y, False, True)
    for p, q in zip(a, b, strict=True):
        c.segment(p, q, color=DONE, width=2.0)
    words(c, 3.3, 0.4, "two neighbours")
    words(c, 10.55, 0.4, "one block")


@figure("p9-11-cut-with-blue", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Four cards in a row. 1: a photon reaches the dye, which gets a star. 2: an arrow takes one electron from the dye to the ring between two T. 3: the ring opens, first one bond and then the other. 4: the electron goes back to the dye, and the two T are free.")
def cut(c):
    """P9, Chapter 11, fig:rcl-cut."""
    page(c, FULL, 2.5)
    for k, title in enumerate(("light", "a loan", "the ring opens", "back home")):
        x = 0.2 + 3.32 * k
        card(c, x, 0.3, x + 3.1, 6.1, color=GREY)
        words(c, x + 1.55, 5.7, "\\textbf{" + str(k + 1) + "} " + title)
        # the dye
        dye = (x + 1.55, 4.1)
        c.ellipse(dye, 0.85, 0.42, color=INK, fill=tint("#C9A400", 0.6), width=1.0) if hasattr(c, "ellipse") else c.rounded_rect(dye[0] - 0.85, dye[1] - 0.4, dye[0] + 0.85, dye[1] + 0.4, 0.35, color=INK, fill=tint("#C9A400", 0.6), width=1.0)
        words(c, *dye, "dye")
        # the two letters
        for f in (-1, 1):
            u = x + 1.55 + f * 0.85
            card(c, u - 0.38, 0.75, u + 0.38, 1.75, color=INK, fill=tint("#1D4ED8", 0.85))
            words(c, u, 1.25, "T")
        bonds = {0: (1, 1), 1: (1, 1), 2: (0, 2), 3: (0, 0)}[k]
        for v, kind in zip((1.52, 0.98), bonds, strict=True):
            if kind:
                c.segment((x + 1.08, v), (x + 2.02, v), color=INK if kind == 1 else BAD, width=2.0, dash="solid" if kind == 1 else "dashed")
    photon(c, (0.45, 5.25), (1.05, 4.6), 430)
    star(c, 2.85, 4.4)
    way(c, (5.07, 3.6), (5.07, 1.95), color=DONE)
    words(c, 5.25, 2.85 + 0.22, "one", pos="right", color=DONE)
    words(c, 5.25, 2.85 - 0.22, "electron", pos="right", color=DONE)
    words(c, 8.39, 2.85, "one bond, then", color=BAD)
    words(c, 8.39, 2.35, "the other", color=BAD)
    way(c, (11.71, 1.95), (11.71, 3.6), color=DONE)
    words(c, 11.89, 2.85 + 0.22, "one", pos="right", color=DONE)
    words(c, 11.89, 2.85 - 0.22, "electron", pos="right", color=DONE)


@figure("p9-11-error-in-the-text", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Two strands of letters, A C T T G A. Upper strand: the machine has passed four letters and written T G A A as partners, and it goes on. Lower strand: a red bar ties the two T, and the machine stands in front of them after the partners T and G.")
def error(c):
    """P9, Chapter 11, fig:rcl-error-in-text."""
    page(c, FULL, 2.5)
    text, partner = "ACTTGA", "TGAACT"
    for y, tied, done, name in ((3.95, False, 4, "sound"), (0.75, True, 2, "tied")):
        words(c, 0.3, y + 0.5, name, pos="right", color=BAD if tied else INK)
        for k, s in enumerate(text):
            x = 2.4 + 1.3 * k
            hurt = tied and k in (2, 3)
            card(c, x - 0.42, y - 0.42, x + 0.42, y + 0.42, color=BAD if hurt else INK, fill=tint(BAD, 0.85) if hurt else "white")
            words(c, x, y, s)
            if k < done:
                card(c, x - 0.42, y + 0.7, x + 0.42, y + 1.54, color=DONE, fill=tint(DONE, 0.85))
                words(c, x, y + 1.12, partner[k])
        c.segment((1.6, y - 0.55), (9.7, y - 0.55), color=GREY, width=1.4)
        if tied:
            c.segment((5.0 + 0.42, y), (6.3 - 0.42, y), color=BAD, width=3.0)
        x = 2.4 + 1.3 * done
        c.rounded_rect(x - 0.6, y - 0.65, x + 0.6, y + 1.8, 0.2, color=GREY, width=1.6, fill=tint(GREY, 0.85), layer=BACK)
        way(c, (x + 0.1, y + 1.1), (x + 0.55, y + 1.1), color=INK) if not tied else words(c, x, y + 1.12, "?", color=BAD)
        words(c, 10.3, y + 0.75, "the machine", pos="right")
        words(c, 10.3, y + 0.25, "stands still" if tied else "goes on", pos="right", color=BAD if tied else INK)


@figure("p9-11-check-make-or-mend", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="A table with the columns make and mend, both empty, and five lines: a dye takes the photon; both bonds in about one picosecond; an electron is lent and comes back; the letter itself takes the photon; one bond after the other.")
def make_or_mend(c):
    """P9, Chapter 11, fig:rcl-check-make."""
    page(c, FULL, 2.4)
    rows = [("A dye takes the photon", "", ""), ("Both bonds in about one picosecond", "", ""), ("An electron is lent and comes back", "", ""), ("The letter itself takes the photon", "", ""), ("One bond after the other", "", "")]
    grid(c, (0.4, 8.7, 11.4), 5.6, ("What happens", "Make", "Mend"), rows, 0.92, first=0.92)
    for k in range(5):
        for x in (9.15, 11.9):
            y = 5.6 - 0.92 - 0.92 * k
            c.polygon([(x - 0.2, y - 0.2), (x + 0.2, y - 0.2), (x + 0.2, y + 0.2), (x - 0.2, y + 0.2)], fill="white", color=GREY, width=1.0)


@figure("p9-11-map-of-a-vitamin", size=(FULL, 2.7), aspect="auto", kind="map",
        alt="Five names in boxes. Provitamin D3 on the left and previtamin D3 in the middle, with straight arrows in both directions. From the previtamin straight arrows in both directions to lumisterol above and to tachysterol below. A wavy arrow goes from the previtamin to vitamin D3 on the right, marked warmth.")
def vitamin(c):
    """P9, Chapter 11, fig:rcl-map."""
    page(c, FULL, 2.7)

    def box(x, y, s, note, color=INK, fill="white"):
        card(c, x - 1.45, y - 0.55, x + 1.45, y + 0.55, color=color, fill=fill)
        words(c, x, y + 0.2, s)
        words(c, x, y - 0.25, note, color=GREY)

    m = (6.6, 3.4)
    box(1.75, 3.4, "provitamin D$_3$", "ring closed")
    box(*m, "previtamin D$_3$", "ring open", STAR, tint(STAR, 0.88))
    box(11.75, 3.4, "vitamin D$_3$", "hydrogen moved", DONE, tint(DONE, 0.88))
    box(6.6, 6.05, "lumisterol", "ring closed")
    box(6.6, 0.75, "tachysterol", "double bond turned")
    for d in (0.16, -0.16):
        p, q = (3.35, 3.4 + d), (5.0, 3.4 + d)
        photon(c, *((p, q) if d > 0 else (q, p)), 300, 1.6)
        for y0, y1 in ((4.1, 5.35), (2.7, 1.45)):
            p, q = (6.6 + d, y0), (6.6 + d, y1)
            photon(c, *((p, q) if d > 0 else (q, p)), 300, 1.6)
    wavy(c, (8.2, 3.4), (10.15, 3.4))
    words(c, 9.15, 3.85, "warmth")
    words(c, 4.18, 3.95, "light")
    words(c, 7.05, 4.72, "light", pos="right")
    words(c, 7.05, 2.08, "light", pos="right")


@figure("p9-11-error-light-is-only-strong-heat", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A table with three rows. The chain with four electrons, both marks outside: trans ring in warmth, cis ring in light. The chain with six electrons, both marks outside: cis ring in warmth, trans ring in light. Two double bonds of two molecules: nothing in warmth, ring of four in light.")
def table(c):
    """P9, Chapter 11, fig:rcl-strong-heat."""
    page(c, FULL, 2.0)
    rows = [("Chain, 4 electrons, both marks outside", "trans ring", "cis ring"), ("Chain, 6 electrons, both marks outside", "cis ring", "trans ring"), ("Two double bonds of two molecules", "nothing in one step", "ring of four")]
    colors = {(k, j): (GREY if j == 1 else DONE) for k in range(3) for j in (1, 2)}
    grid(c, (0.4, 7.2, 10.9), 4.5, ("Start", "In warmth", "In light"), rows, 1.1, first=1.15, colors=colors)
