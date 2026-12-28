"""P10, Chapter 3: atoms, becquerels and grams, two ways out of a nucleus, and beryllium-7. The half-lives come from data/P10/nuclides."""

import itertools

from _p10_clk import (
    BACK,
    BETA,
    CAPTURE,
    DAUGHTER,
    FILL,
    FULL,
    GREY,
    INK,
    MARK,
    MOTHER,
    PALE,
    WATER,
    Plot,
    atom,
    card,
    field,
    figure,
    lines,
    math,
    np,
    page,
    rect,
    table,
    ten,
    tint,
    way,
    words,
)


@figure("p10-03-three-questions", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three cards. The first asks how many atoms are there, with 24 discs, the letter N and the unit one. The second asks how many decay in a second, with clicks on a line, the letter A and the becquerel. The third asks how long does it go on, with a falling curve, the half-life and a unit of time.")
def three_questions(c):
    """P10, Chapter 3, fig:clk-three-questions."""
    page(c, FULL, 2.7)
    heads = (("how many atoms", "are there?"), ("how many decay", "in one second?"), ("how long does", "it go on?"))
    signs = ((r"N", "a number"), (r"\mathcal{A}", "becquerel"), (r"t_{1/2}", "seconds to years"))
    for k in range(3):
        x = 0.1 + 4.5 * k
        card(c, x, 0.3, x + 4.25, 6.6, color=PALE)
        lines(c, x + 2.12, 6.15, heads[k], pos="center")
        c.label((x + 2.12, 1.75), signs[k][0], pos="center", size="large")
        words(c, x + 2.12, 0.95, signs[k][1], color=GREY)
    field(c, 1.12, 4.65, 6, 0.44, ["mother"] * 24, 0.16)
    c.segment((4.95, 3.3), (8.5, 3.3), color=GREY, width=0.9)
    for t in np.sort(np.random.default_rng(4).uniform(5.1, 8.35, 13)):
        c.segment((t, 3.3), (t, 4.3), color=MOTHER, width=1.5)
    c.segment((9.7, 2.9), (13.0, 2.9), color=INK, width=0.9)
    c.segment((9.7, 2.9), (9.7, 5.0), color=INK, width=0.9)
    u = np.linspace(0, 3.2, 90)
    c.path([(9.7 + q, 2.9 + 1.95 * 0.5 ** (q / 1.1)) for q in u], color=MOTHER, width=2.0)
    c.segment((9.7, 3.875), (10.8, 3.875), color=GREY, width=0.9, dash="dashed")
    c.segment((10.8, 2.9), (10.8, 3.875), color=GREY, width=0.9, dash="dashed")


@figure("p10-03-few-fast-or-many-slow", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="Two cards. Left 17 discs with the half-life 6 hours, right 173 discs with the half-life 60 hours. Under both stands: two decays in each hour.")
def few_or_many(c):
    """P10, Chapter 3, fig:clk-few-or-many."""
    page(c, FULL, 2.7)
    for x0, n, columns, half in ((0.1, 17, 6, "6 hours"), (6.9, 173, 19, "60 hours")):
        card(c, x0, 0.25, x0 + 6.45, 6.6, color=PALE)
        words(c, x0 + 3.22, 6.1, f"\\textbf{{{n} atoms}}")
        field(c, x0 + 3.22 - 0.31 * (columns - 1) / 2, 5.35 if n > 20 else 4.5, columns, 0.31, ["mother"] * n, 0.115)
        words(c, x0 + 3.22, 1.75, "half-life " + half)
        words(c, x0 + 3.22, 0.95, "2 decays in each hour", color=DAUGHTER)


SHOWN = {"carbon-14": ("C-14", "r"), "fluorine-18": ("F-18", "r"), "potassium-40": ("K-40", "l"), "cobalt-60": ("Co-60", "r"), "strontium-90": ("Sr-90", "r"), "molybdenum-99": ("Mo-99", "l"),
         "technetium-99m": ("Tc-99m", "r"), "technetium-99": ("Tc-99", "r"), "iodine-131": ("I-131", "r"), "caesium-137": ("Cs-137", "l"), "lutetium-177": ("Lu-177", "low"),
         "polonium-210": ("Po-210", "r"), "radon-222": ("Rn-222", "up"), "radium-226": ("Ra-226", "l"), "thorium-232": ("Th-232", "l"), "uranium-238": ("U-238", "up")}
SPANS = ((3600, "1 h"), (86400, "1 day"), (3.156e7, "1 year"), (3.156e10, "1000 years"), (3.156e13, "1 million years"), (3.156e16, "1 billion years"))


@figure("p10-03-becquerels-in-a-gram", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Sixteen points on two axes with equal factors: decays per second in one gram against the half-life. They fall along one line from fluorine-18 at 10 to the 18.5 and two hours to thorium-232 at 10 to the 3.6 and 14 billion years.")
def in_a_gram(c):
    """P10, Chapter 3, fig:clk-gram."""
    page(c, FULL, 3.6)
    f = Plot(c, (1.4, 1.3, 13.2, 8.2), (3.2, 18.2), (3, 19.4))
    for y in range(3, 20, 3):
        f.level(y, color="#ECEEF1", width=0.6, dash="solid")
    f.axes(yticks=range(3, 19, 3), fy=ten, xlabel="", ylabel="decays per second in one gram")
    for t, name in SPANS:
        u = math.log10(t)
        f.upright(u, color="#ECEEF1", width=0.6, dash="solid")
        (x, y) = f.at(u, 3)
        c.segment((x, y - 0.09), (x, y), color=INK, width=0.6)
        words(c, min(x, 12.0), y - 0.32, name, size="footnotesize", tick=True)
    words(c, 7.3, 0.4, "half-life")
    line = math.log10(math.log(2) * 6.02214076e23 / 100)
    f.points([3.2, 18.2], [line - 3.2, line - 18.2], color=GREY, width=1.0, dash="dashed")
    half = {r["nuclide"]: float(r["half_life_s"]) for r in table("nuclides", "computed.csv")}
    gram = {r["nuclide"]: float(r["becquerels_in_1_g"]) for r in table("nuclides", "computed.csv")}
    for name, (short, side) in SHOWN.items():
        u, v = math.log10(half[name]), math.log10(gram[name])
        c.circle(f.at(u, v), 0.075, color=MOTHER, fill=MOTHER, layer=MARK)
        dx, dy, pos = {"r": (0.22, 0.28, "right"), "l": (-0.22, -0.3, "left"), "up": (0.2, 0.75, "right"), "low": (-0.15, -0.8, "left")}[side]
        f.text(u + dx, v + dy, short, pos=pos)
    f.text(13.4, 14.5, "dashed: the line for", pos="center", color=GREY)
    f.text(13.4, 13.4, "100 grams in a mole", pos="center", color=GREY)


@figure("p10-03-check-grams-or-becquerels", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Two equal bottles with labels. Bottle A: 1000 Bq, half-life 1 day. Bottle B: 1000 Bq, half-life 100 days.")
def bottles(c):
    """P10, Chapter 3, fig:clk-two-bottles."""
    page(c, FULL, 1.9)
    for x, name, half in ((3.6, "A", "1 day"), (9.85, "B", "100 days")):
        c.path([(x - 0.45, 4.35), (x - 0.45, 3.85), (x - 1.6, 3.35), (x - 1.6, 0.3), (x + 1.6, 0.3), (x + 1.6, 3.35), (x + 0.45, 3.85), (x + 0.45, 4.35)], color="#7A93A8", width=2.0, closed=True, fill="#F4F8FB", layer=BACK)
        rect(c, x - 0.6, 4.25, x + 0.6, 4.65, color="#374151", fill=PALE)
        rect(c, x - 1.35, 0.6, x + 1.35, 3.0, color=GREY, fill="white", width=0.8)
        words(c, x, 2.6, "\\textbf{" + name + "}")
        words(c, x, 2.0, "1000 Bq")
        words(c, x, 1.4, "half-life")
        words(c, x, 0.95, half)


@figure("p10-03-two-exits-one-clock", size=(FULL, 2.7), aspect="auto", kind="mechanism",
        alt="A glass jar with water. Near its floor it has a wide hole on the left with a thick jet and a narrow hole on the right with a thin jet. A dashed line marks the one level of the water, with an arrow downward.")
def two_exits(c):
    """P10, Chapter 3, fig:clk-two-exits."""
    page(c, FULL, 2.7)
    x0, x1, y0, y1 = 4.9, 8.5, 2.4, 6.4
    rect(c, x0, y0, x1, 5.3, color=None, fill=tint(WATER, 0.72), layer=BACK)
    for x in (x0, x1):
        g = 0.24 if x == x0 else 0.09
        c.segment((x, y0), (x, y0 + 0.25), color="#7A93A8", width=2.6)
        c.segment((x, y0 + 0.25 + 2 * g), (x, y1), color="#7A93A8", width=2.6)
        s = -1 if x == x0 else 1
        u = np.linspace(0, 1.9, 40)
        low = [(x + s * q, y0 + 0.25 - 0.62 * q * q) for q in u]
        high = [(x + s * q, y0 + 0.25 + 2 * g - 0.62 * q * q) for q in u]
        c.polygon([p for p in low + high[::-1] if p[1] > 0.05], fill=tint(WATER, 0.45), color=None, layer=FILL)
    c.segment((x0, y0), (x1, y0), color="#7A93A8", width=2.6)
    c.segment((x0 - 0.5, 5.3), (x1 + 0.5, 5.3), color=INK, width=1.0, dash="dashed")
    way(c, (6.7, 5.2), (6.7, 4.35), color=INK, width=1.8)
    lines(c, x1 + 0.65, 5.52, ("one level: the atoms", "that are left"))
    lines(c, 0.2, 3.3, ("a wide hole:", "the first way"))
    lines(c, 10.6, 2.2, ("a narrow hole:", "the second way"))


@figure("p10-03-potassium-split", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A square of ten rows of ten small squares, 89 in teal and 11 in violet. From a box potassium-40 a blue arrow with the letter beta goes to calcium-40, 89.28 percent, and a violet arrow with the letter epsilon goes to argon-40, 10.72 percent.")
def potassium(c):
    """P10, Chapter 3, fig:clk-potassium-split."""
    page(c, FULL, 2.6)
    for k in range(100):
        x, y = 0.4 + 0.52 * (k % 10), 5.5 - 0.52 * (k // 10)
        color = BETA if k < 89 else CAPTURE
        rect(c, x, y, x + 0.44, y + 0.44, color=color, fill=tint(color, 0.55), width=0.8)
    words(c, 2.95, 0.4, "a hundred decays")
    card(c, 8.1, 4.9, 11.6, 5.9, color=INK)
    words(c, 9.85, 5.4, "potassium-40")
    for x, name, share, color, sign in ((7.7, "calcium-40", "89.28 percent", BETA, r"\beta^-"), (11.7, "argon-40", "10.72 percent", CAPTURE, r"\varepsilon")):
        card(c, x - 1.45, 1.35, x + 1.45, 2.3, color=INK)
        words(c, x, 1.82, name)
        words(c, x, 0.85, share, color=color)
        c.arrow((9.3 if x < 9 else 10.4, 4.85), (x, 2.4), color=color, width=3.4 if x < 9 else 1.3)
        c.label((7.75 if x < 9 else 11.75, 3.75), sign, pos="center", color=color, size="large")


def cage():
    """The 60 corners and the 90 edges of the cage, with the radius 1."""
    g = (1 + math.sqrt(5)) / 2
    pts = set()
    for a, b, d in ((0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)):
        for s in itertools.product((1, -1), repeat=3):
            p = (a * s[0], b * s[1], d * s[2])
            for r in range(3):
                pts.add(tuple(round(p[(q + r) % 3], 9) + 0.0 for q in range(3)))
    pts = np.array(sorted(pts))
    far = np.linalg.norm(pts[:, None] - pts[None], axis=2)
    edges = [(i, j) for i in range(60) for j in range(i + 1, 60) if far[i, j] < 2.01]
    return pts / np.linalg.norm(pts[0]), edges


@figure("p10-03-electron-near-the-nucleus", size=(FULL, 2.8), aspect="auto", kind="structure",
        alt="Left a beryllium atom among eight others in a metal, right one inside a cage of 60 carbon atoms. Around each nucleus lies a cloud, darker in the middle in the right picture. Under them the half-lives 53.12 and 52.68 days.")
def beryllium(c):
    """P10, Chapter 3, fig:clk-electron-near."""
    page(c, FULL, 2.8)
    pts, edges = cage()
    a, b = math.radians(17), math.radians(11)
    turn = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]) @ np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    q = pts @ turn.T
    x, y, r = 10.0, 4.1, 2.25
    for i, j in edges:
        near = q[i, 2] + q[j, 2] > 0
        c.segment((x + r * q[i, 0], y + r * q[i, 1]), (x + r * q[j, 0], y + r * q[j, 1]), color="#4B5563" if near else "#D5D9DF", width=1.2 if near else 0.8, layer=MARK if near else BACK)
    for u, v in itertools.product((-1, 0, 1), repeat=2):
        if u or v:
            c.circle((3.4 + 1.5 * u, y + 1.5 * v), 0.6, color=GREY, fill=tint(GREY, 0.75), width=0.8)
    for u, inner in ((3.4, 0.62), (x, 0.3)):
        for k in range(9, 0, -1):
            size = 0.86 * k / 9
            c.circle((u, y), size, color=None, fill=tint(CAPTURE, 0.95 - (0.95 - inner) * (1 - k / 10) ** 1.3))
        atom(c, u, y, 0.1)
    for u, head, half in ((3.4, "in the metal", "half-life 53.12 days"), (x, "inside a cage of 60 carbon atoms", "half-life 52.68 days")):
        words(c, u, 1.15, head)
        words(c, u, 0.6, half, color=MOTHER)
    words(c, 13.3, 6.8, "a sketch", pos="left", color="mutedtext")


