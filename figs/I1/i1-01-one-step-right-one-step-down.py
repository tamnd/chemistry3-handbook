"""I1, Chapter 1, Section 3: the three diagonal pairs, their ions, three carbonates, and where the likeness stops."""

from chb.figlib import FULL, figure

from _i1_01 import DOWN, ION, MARK, NUMBER, SERIES, UP, WRONG, Graph, Map, box, ce, page, rect, say, words

COLOURS = "real"   # one colour for each pair in every figure of the section

PAIRS = (("Li", "Mg", "Na", "#CFE0F5"), ("Be", "Al", "Mg", "#F9E3C2"), ("B", "Si", "Al", "#CDE9E4"))


@figure("i1-01-lithium-nitride-and-others", size=(FULL, 2.55), kind="drawing",
        alt="Three columns, sodium, lithium and magnesium, and six lines. Lithium shares four lines with magnesium: it makes a nitride, it gives only the "
            "ordinary oxide, its chloride takes water from the air, its carbonate, phosphate and fluoride dissolve badly. It shares two lines with sodium: "
            "the ion has the charge 1+, and the chloride has one chlorine.")
def lithium_like(c):
    page(c, FULL, 2.55)
    xs = {"Na": 8.6, "Li": 10.6, "Mg": 12.6}
    for s, x in xs.items():
        rect(c, x - 0.42, 5.55, x + 0.42, 6.35, fill="#CFE0F5" if s != "Na" else "#F4F6F8", width=0.9)
        c.label((x, 5.95), rf"\mathrm{{{s}}}", pos="center", gap=0)
    lines = (("makes a nitride in air", "Mg"), ("burns to the ordinary oxide only", "Mg"), ("chloride takes water from the air", "Mg"),
             ("carbonate, phosphate, fluoride dissolve badly", "Mg"), ("the ion has one charge", "Na"), ("one chlorine in the chloride", "Na"))
    for i, (text, partner) in enumerate(lines):
        y = 4.95 - 0.88 * i
        if i:
            c.segment((0.1, y + 0.44), (13.3, y + 0.44), color="light", width=0.6)
        words(c, 0.15, y, text, pos="right")
        a, b = sorted((xs["Li"], xs[partner]))
        colour = SERIES[0] if partner == "Mg" else SERIES[1]
        c.segment((a, y), (b, y), color=colour, width=5)
        for x in (a, b):
            c.circle((x, y), 0.2, fill=colour, color=colour, width=0.8)
        other = xs["Na" if partner == "Mg" else "Mg"]
        c.circle((other, y), 0.17, fill="white", color="muted", width=1.0)


@figure("i1-01-three-diagonal-pairs", size=(0.9 * FULL, 1.9), kind="periodic-table",
        alt="Rows 2 and 3 of the main groups. Three thick arrows go one square right and one square down: from Li to Mg, from Be to Al, from B to Si.")
def three_pairs(c):
    page(c, 0.9 * FULL, 1.9)
    m = Map(c, 0.7, 4.1, 1.36, 1.75, gap=0.35, first=2, last=3)
    m.all()
    m.heads()
    for n, (a, b, _, fill) in enumerate(PAIRS):
        for s in (a, b):
            m.square(s, fill, width=1.0, color="ink", word="")
    for n, (a, b, _, _) in enumerate(PAIRS):
        p, q = m.at(a), m.at(b)
        dx, dy = q[0] - p[0], q[1] - p[1]
        c.arrow((p[0] + 0.24 * dx, p[1] + 0.24 * dy), (p[0] + 0.76 * dx, p[1] + 0.76 * dy), color=SERIES[n], width=2.6)


@figure("i1-01-two-trends-cancel", size=(0.9 * FULL, 2.35), kind="structure",
        alt="Four ions as discs at one scale in a square. Upper left lithium, 90 pm. To the right beryllium, 59: smaller. Below lithium sodium, 116: larger. "
            "On the diagonal magnesium, 86, nearly as large as lithium.")
def cancel(c):
    page(c, 0.9 * FULL, 2.35)
    k = 0.0098
    spots = {"Li": (3.0, 4.45), "Be": (9.0, 4.45), "Na": (3.0, 1.35), "Mg": (9.0, 1.35)}
    charge = {"Li": "+", "Be": "2+", "Na": "+", "Mg": "2+"}
    for s, (x, y) in spots.items():
        r = k * ION[s]
        c.circle((x, y), r, fill="#CFE0F5" if s in ("Li", "Mg") else "#F4F6F8", color="ink", width=1.1)
        c.label((x, y), rf"\mathrm{{{s}^{{{charge[s]}}}}}", pos="center", gap=0)
        side = "left" if x < 5 else "right"
        c.label((x + (-r if x < 5 else r), y), str(ION[s]), pos=side, gap=5)
    c.arrow((4.3, 4.45), (8.1, 4.45), color=DOWN, width=2.2)
    words(c, 6.2, 4.8, "smaller")
    c.arrow((3.0, 3.35), (3.0, 2.68), color=UP, width=2.2)
    words(c, 2.8, 3.02, "larger", pos="left")
    c.arrow((9.0, 3.6), (9.0, 2.4), color=UP, width=2.2)
    words(c, 9.2, 3.0, "larger", pos="right")
    c.arrow((4.3, 1.35), (7.95, 1.35), color=DOWN, width=2.2)
    words(c, 6.2, 1.0, "smaller")
    c.path([(3.95, 3.95), (8.15, 1.85)], color=MARK, width=1.8, dash="dashed")
    words(c, 7.3, 3.45, "nearly the same", color=MARK)


@figure("i1-01-charge-over-size", size=(0.9 * FULL, 2.7), kind="graph",
        alt="Charge of the ion, 1 to 4, against its radius, 41 to 116 pm. Thick lines join Li+ at 90 with Mg2+ at 86, Be2+ at 59 with Al3+ at 67.5, and B3+ at 41 with "
            "Si4+ at 54. The lines are steep: nearly the same size, another charge. Na+ stands apart at 116.")
def charge_size(c):
    page(c, 0.9 * FULL, 2.7)
    g = Graph(c, 1.0, 1.15, 11.4, 6.2, (30, 130), (0, 4.4))
    g.frame(xs=range(40, 121, 20), ys=(1, 2, 3, 4), ylabels=["1+", "2+", "3+", "4+"], xname="radius in pm", yname="charge")
    q = {"Li": 1, "Na": 1, "Be": 2, "Mg": 2, "Al": 3, "B": 3, "Si": 4}
    for n, (a, b, _, _) in enumerate(PAIRS):
        g.line([(ION[a], q[a]), (ION[b], q[b])], color=SERIES[n], width=4)
    side = {"Mg": "right", "Si": "right", "Al": "right", "Li": "left", "Be": "left", "B": "left", "Na": "right"}
    for s, z in q.items():
        x, y = g.dot(ION[s], z, r=0.1)
        c.label((x, y), rf"\mathrm{{{s}}}", pos=side[s], gap=7)


@figure("i1-01-two-carbonates-ladder", size=(0.95 * FULL, 2.7), kind="energy-profile",
        alt="Three arrows up from one line, at one scale. Magnesium carbonate to magnesium oxide and carbon dioxide 101 kJ/mol, lithium carbonate 224, sodium "
            "carbonate 323. Lithium lies between the other two.")
def ladder(c):
    page(c, 0.95 * FULL, 2.7)
    k, low = 0.0156, 0.85
    for i, (s, oxide, printed) in enumerate((("MgCO3", "MgO", 101), ("Li2CO3", "Li2O", 224), ("Na2CO3", "Na2O", 323))):
        x = 0.1 + 4.3 * i
        e = NUMBER[s + ", H"]
        fill = "ink"
        c.segment((x, low), (x + 1.9, low), width=1.8, color=fill)
        c.segment((x + 1.6, low + k * e), (x + 3.8, low + k * e), width=1.8, color=fill)
        c.arrow((x + 1.75, low), (x + 1.75, low + k * e), color=UP, width=2.6)
        c.label((x + 1.75, low + 0.5 * k * e), say(e, printed), pos="left", gap=7, color=UP)
        c.label((x + 0.95, low), ce(s), pos="below", gap=5)
        c.label((x + 2.7, low + k * e), ce(oxide) + " + " + ce("CO2"), pos="above", gap=5)
    words(c, 0.1, 6.4, "kJ/mol", pos="right", color="mutedtext")


@figure("i1-01-where-the-diagonal-fails", size=(FULL, 1.95), kind="drawing",
        alt="Three small maps. LiCl above NaCl with an equals sign, and on the diagonal MgCl2 with a crossed equals sign. BeCl2 above MgCl2 the same, and AlCl3 "
            "different. BCl3 above AlCl3 the same, and SiCl4 different.")
def fails(c):
    page(c, FULL, 1.95)
    chloride = {"Li": "LiCl", "Na": "NaCl", "Mg": "MgCl2", "Be": "BeCl2", "Al": "AlCl3", "B": "BCl3", "Si": "SiCl4"}
    w, h = 1.62, 1.35
    for n, (a, diagonal, below, fill) in enumerate(PAIRS):
        x, y = 0.15 + 4.6 * n, 4.6
        for i, j, s in ((0, 0, a), (0, 1, below), (1, 1, diagonal)):
            u, v = x + 2.25 * i, y - 2.35 * j
            rect(c, u, v - h, u + w, v, fill=fill if j == 0 or i == 0 else "white", width=0.9)
            c.label((u + w / 2, v - h / 2), ce(chloride[s]), pos="center", gap=0)
        c.label((x + w / 2, y - h - 0.5), r"\mathbf{=}", pos="center", gap=0, color=MARK, size="large")
        c.label((x + w + 0.42, y - h - 0.5), r"\mathbf{\neq}", pos="center", gap=0, color=WRONG, size="large")


@figure("i1-01-check-diagonal-or-column", size=(0.95 * FULL, 2.1), kind="drawing",
        alt="Six numbered cards. 1: lithium makes a nitride in air. 2: LiCl has one chlorine atom. 3: the oxide of boron gives an acid. 4: BCl3 has three "
            "chlorine atoms. 5: BeO reacts with acids and with bases. 6: the ion of beryllium has two charges.")
def cards(c):
    page(c, 0.95 * FULL, 2.1)
    facts = (("Lithium makes", "a nitride in air."), ("LiCl has one", "chlorine atom."), ("The oxide of boron", "gives an acid."),
             (r"BCl$_3$ has three", "chlorine atoms."), ("BeO reacts with", "acids and bases."), ("The ion of beryllium", "has two charges."))
    for i, (one, two) in enumerate(facts):
        x, y = 0.1 + 4.25 * (i % 3), 2.8 - 2.6 * (i // 3)
        box(c, x, y, x + 4.1, y + 2.35)
        c.circle((x + 0.45, y + 1.88), 0.27, fill=MARK, color=MARK, width=0.6)
        c.label((x + 0.45, y + 1.88), str(i + 1), pos="center", gap=0, color="white")
        words(c, x + 0.2, y + 1.1, one, pos="right")
        words(c, x + 0.2, y + 0.55, two, pos="right")
