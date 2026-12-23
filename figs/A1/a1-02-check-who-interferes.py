"""A1, Chapter 2, fig:sep-check-who. Three pairs of an analyte and a neighbour, and the question that the method asks."""

from _a1_02 import ANALYTE, GREY, MATRIX, STRUT, TITRANT, W, WATER, box, lines, page, round_way

from chb.figlib import FULL, figure

H = 2.75


@figure("a1-02-check-who-interferes", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three panels. (a) Calcium and magnesium in a solution, and open rings: a partner that grips both. (b) Calcium and magnesium in a flame, and a line of light at a colour that only calcium "
            "has. (c) White cubes of salt and grey crystals of sugar together on the pan of a balance.")
def who(c):
    page(c, FULL, H)
    s = W / 3
    for i, (name, pair, asks) in enumerate((("a", "calcium, beside magnesium", "a partner that grips both"),
                                            ("b", "calcium, beside magnesium", "light that only calcium has"),
                                            ("c", "salt, beside sugar", "the mass on a pan"))):
        x = (i + 0.5) * s
        c.text((x, 6.45), STRUT + f"\\textbf{{({name})}} {pair}")
        lines(c, x, 0.75, ("\\emph{The method asks by}", asks), color="mutedtext")

    def ca(x, y):
        c.circle((x, y), 0.2, n=28, fill=ANALYTE, color=None)

    def mg(x, y, a=0.17):
        c.polygon([(x - a, y - a), (x + a, y - a), (x + a, y + a), (x - a, y + a)], fill=MATRIX, color=None)

    x = 0.5 * s
    box(c, x - 1.8, 1.6, x + 1.8, 5.6, fill=WATER, color="#5B86B8", width=1.0)
    for u, v in ((-1.0, 4.9), (0.35, 4.7), (1.15, 3.5)):
        ca(x + u, v)
    for u, v in ((-0.55, 3.75), (1.2, 4.95)):
        mg(x + u, v)
    for k in range(5):
        c.arc((x - 1.3 + 0.65 * k, 2.4), 0.24, 35 + 80 * k, 325 + 80 * k, color=TITRANT, width=2.6)
    x = 1.5 * s
    flame = round_way([(x - 1.47, 1.7), (x - 1.12, 2.3), (x - 1.08, 3.3), (x - 1.32, 4.4), (x - 1.47, 5.1), (x - 1.62, 4.4), (x - 1.86, 3.3), (x - 1.82, 2.3)], 8)
    c.polygon(flame, fill="#FDE9C8", color="#C2803A", width=1.0)
    ca(x - 1.47, 3.6)
    mg(x - 1.47, 2.6)
    c.text((x + 0.7, 5.35), STRUT + "light", color="mutedtext")
    c.segment((x - 0.55, 2.2), (x + 1.95, 2.2), color="ink", width=1.0)
    c.text((x + 0.7, 1.8), STRUT + "colour", color="mutedtext")
    c.segment((x + 0.0, 2.2), (x + 0.0, 4.9), color=ANALYTE, width=3.0)
    c.segment((x + 1.4, 2.2), (x + 1.4, 4.2), color=MATRIX, width=3.0)
    c.text((x + 0.13, 4.75), STRUT + "Ca", pos="right", color=ANALYTE)
    c.text((x + 1.4, 4.5), STRUT + "Mg", color=MATRIX)
    x = 2.5 * s
    c.polygon([(x - 1.6, 1.7), (x + 1.6, 1.7), (x + 1.6, 2.7), (x - 1.6, 2.7)], fill="#E5E7EB", color="#4B5563", width=1.1)
    box(c, x - 0.75, 1.92, x + 0.75, 2.48, fill="#1F2937", color=None)
    c.text((x, 2.2), r"\sffamily 5.00 g", color="white")
    c.segment((x, 2.7), (x, 3.0), color="#4B5563", width=3.0)
    c.segment((x - 1.45, 3.05), (x + 1.45, 3.05), color="#4B5563", width=2.4)
    for k in range(6):
        u = x - 1.05 + 0.42 * k
        for j in range(2 if k in (0, 5) else 3):
            if (k + j) % 2:
                box(c, u - 0.14, 3.13 + 0.33 * j, u + 0.14, 3.41 + 0.33 * j, fill="white", color=ANALYTE, width=1.2)
            else:
                c.polygon([(u - 0.17, 3.14 + 0.33 * j), (u + 0.1, 3.14 + 0.33 * j), (u + 0.17, 3.4 + 0.33 * j), (u - 0.1, 3.4 + 0.33 * j)], fill="#D1D5DB", color=GREY, width=1.0)
    c.text((x - 0.75, 4.75), STRUT + "salt", color=ANALYTE)
    c.text((x + 0.75, 4.75), STRUT + "sugar", color=GREY)
