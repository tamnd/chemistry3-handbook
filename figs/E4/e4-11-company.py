"""E4, Chapter 11, Section 3: ions in pairs, what a program asks for, and what a wrong number does to the index."""

from _e4_gwt import (
    BAD,
    BIG,
    BROWN,
    CA,
    FULL,
    GREY,
    INK,
    LEAF,
    MARK,
    PALE,
    SO,
    SULFUR,
    WATER,
    Plot,
    W,
    ball,
    bold,
    card,
    figure,
    lines,
    np,
    page,
    rect,
    ring,
    signed,
    speciate,
    spring,
    tint,
    way,
    words,
)


@figure("e4-11-ions-in-company", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="A piece of water with ten calcium ions and ten sulfate ions. Seven calcium ions drift by themselves. Three each touch a sulfate ion and form a pair. Beside it stands the count: seven free, three in pairs, and the laboratory counts ten.")
def company(c):
    """E4, Chapter 11, fig:gwt-company."""
    page(c, FULL, 2.9)
    x1 = 9.1
    rect(c, 0.2, 0.3, x1, 7.1, color=WATER, fill=tint(WATER, 0.88))
    free = [(0.95, 6.3), (3.2, 6.05), (8.3, 6.35), (0.95, 3.6), (4.6, 3.6), (8.3, 3.45), (3.55, 0.85)]
    sulfate = [(2.0, 5.15), (4.75, 5.2), (6.35, 6.4), (2.6, 3.0), (6.4, 3.1), (8.3, 1.85), (6.9, 1.0)]
    pairs = [(6.9, 4.75), (1.65, 1.08), (4.75, 1.9)]
    for x, y in free:
        ball(c, x, y, 0.44, BROWN, CA)
    for x, y in sulfate:
        ball(c, x, y, 0.58, SULFUR, SO)
    for x, y in pairs:
        ball(c, x - 0.44, y, 0.44, BROWN, CA)
        ball(c, x + 0.58, y, 0.58, SULFUR, SO)
        ring_of = [(x + 0.12 + 1.25 * np.cos(t), y + 0.78 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 60)]
        c.path(ring_of, closed=True, color=BAD, width=1.4, dash="dashed", layer=MARK)
    words(c, 9.5, 5.9, "calcium ions", pos="right", color=GREY)
    bold(c, 9.5, 5.2, "7 free", pos="right", color=BROWN)
    bold(c, 9.5, 4.5, "3 in pairs", pos="right", color=BAD)
    c.segment((9.5, 4.08), (12.9, 4.08), color=GREY, width=0.8)
    lines(c, 9.5, 3.65, ["10 on the sheet of", "the laboratory"])
    lines(c, 9.5, 2.0, ["Water molecules and", "all other ions are", "left out."], color=GREY)


SHARES = [("sea water", 0.90, 0.09, 0.01)]
for _name, _title in (("big_spring", "Big Spring"), ("blackbird_spring", "Blackbird Creek spring"), ("jumping_springs", "Jumping Springs")):
    _mg, _t, _ph = spring(_name)
    _s = speciate(_mg, _t or 25.0, _ph or 7.0)              # Jumping Springs: neither stands in the report
    SHARES.append((_title, _s["free"], _s["SO4"], _s["HCO3"]))
assert [round(100 * s[1]) for s in SHARES] == [90, 97, 90, 68]
assert [round(100 * s[2]) for s in SHARES] == [9, 0, 3, 31]


@figure("e4-11-free-and-total", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Four bars of 100 percent for the calcium of four waters. Free: sea water 90 percent, Big Spring 97, Blackbird Creek spring 90, Jumping Springs 68. In Jumping Springs 31 percent go with sulfate.")
def free_total(c):
    """E4, Chapter 11, fig:gwt-free."""
    page(c, FULL, 2.5)
    p = Plot(c, (4.3, 1.25, 12.9, 5.3), (0, 100), (0, 4))
    for k, (name, a, b, d) in enumerate(SHARES):
        y, at = 3.5 - k, 0.0
        for share, color, k0 in ((a, BROWN, 0.35), (b, SULFUR, 0.70), (d, LEAF, 0.55)):
            (u0, v0), (u1, v1) = p.at(at, y - 0.3), p.at(at + 100 * share, y + 0.3)
            rect(c, u0, v0, u1, v1, color=color, fill=tint(color, k0), width=0.8)
            at += 100 * share
        words(c, 4.1, p.at(0, y)[1], name, pos="left")
        p.text(50 * a, y, f"{100 * a:.0f}")
        if b > 0.05:
            p.text(100 * a + 50 * b, y, f"{100 * b:.0f}")
    p.axes((0, 20, 40, 60, 80, 100), (), "share of the calcium, percent", left=False)
    for x, name, color, k0 in ((1.6, "free", BROWN, 0.35), (4.0, "with sulfate", SULFUR, 0.70), (7.7, "with hydrogencarbonate", LEAF, 0.55)):
        rect(c, x, 5.75, x + 0.35, 6.05, color=color, fill=tint(color, k0), width=0.8)
        words(c, x + 0.5, 5.9, name, pos="right")


@figure("e4-11-what-the-program-asks", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Three cards from left to right. What you give: the pH and the temperature, both marked as weak, and the milligrams of each ion. What the program has: a table of constants for pairs and minerals. What you get: the free ions, the pairs, and an index for each mineral.")
def program(c):
    """E4, Chapter 11, fig:gwt-program."""
    page(c, FULL, 2.9)
    w, gap = 3.75, 0.905
    x = [0.2 + k * (w + gap) for k in range(3)]
    for k, name in enumerate(("you give", "the program has", "you get")):
        card(c, x[k], 0.3, x[k] + w, 7.0, color=PALE, width=1.2)
        bold(c, x[k] + w / 2, 6.5, name)
        c.segment((x[k] + 0.3, 6.1), (x[k] + w - 0.3, 6.1), color=GREY, width=0.8, layer=MARK)
    for k in (0, 1):
        way(c, (x[k] + w + 0.12, 3.6), (x[k + 1] - 0.12, 3.6), width=1.8)
    a = x[0]
    for y, name in ((5.35, "pH"), (4.35, "temperature")):
        rect(c, a + 0.25, y - 0.36, a + w - 0.25, y + 0.36, color=BAD, fill=tint(BAD, 0.92), width=1.0, dash="dashed")
        words(c, a + 0.45, y, name, pos="right")
        words(c, a + w - 0.45, y, "weak", pos="left", color=BAD)
    lines(c, a + 0.45, 3.3, ["calcium, mg/L", "magnesium, mg/L", "hydrogencarbonate", "sulfate, chloride", "and the others"], step=0.55)
    lines(c, x[1] + 0.35, 5.45, ["constants:", "pairs of ions", "2.30 for CaSO$_4$", "minerals", "$-$8.48 for calcite", "", "and rounds, until", "nothing changes"], step=0.6)
    lines(c, x[2] + 0.35, 5.45, ["free ions", "ions in pairs", "", "one index for", "each mineral:", "calcite", "gypsum", "table salt"], step=0.6)
    for k, v in enumerate((0.68, -0.64, -2.48)):
        words(c, x[2] + w - 0.3, 5.45 - 0.6 * (5 + k), signed(v, "{:+.2f}"), pos="left", color=WATER)


def index(ph=0.0, ca=1.0, warm=0.0):
    mg, t, p = BIG
    return speciate({**mg, "Ca": mg["Ca"] * ca}, t + warm, p + ph)["SI"]


FAULTS = [("nothing wrong", [index()], INK), ("pH 0.3 too low or too high", [index(-0.3), index(0.3)], BAD), ("calcium 5 percent too high", [index(ca=1.05)], BROWN), ("temperature 5 °C too high", [index(warm=5)], WATER)]
assert [round(v, 2) for f in FAULTS for v in f[1]] == [-0.18, -0.48, 0.12, -0.16, -0.10]


@figure("e4-11-check-which-error-is-worst", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The index of Big Spring is minus 0.18. With the pH 0.3 too low or too high it goes to minus 0.48 or plus 0.12. With calcium 5 percent too high it goes to minus 0.16, and with the temperature 5 degrees too high to minus 0.10.")
def worst(c):
    """E4, Chapter 11, fig:gwt-check-error."""
    page(c, FULL, 2.5)
    p = Plot(c, (5.3, 1.25, 12.9, 6.0), (-0.6, 0.3), (0, 4))
    p.line((0, 0), (0, 4), width=1.2)
    p.text(0.012, 3.85, "full", pos="right", color=GREY)
    base = FAULTS[0][1][0]
    p.line((base, 0), (base, 4), color=GREY, width=0.8, dash="dashed")
    for k, (name, values, color) in enumerate(FAULTS):
        y = 3.4 - 0.95 * k
        words(c, 5.0, p.at(0, y)[1], name, pos="left")
        for v in values:
            if k:
                p.line((base, y), (v, y), color=color, width=2.0)
            ring(c, p.at(v, y), color)
            text = signed(round(v, 2), "{:+.2f}")
            left = v < base - 0.1 or k in (0, 3)
            p.text((min(v, base) if left else v) + (-0.025 if left else 0.025), y, text, pos="left" if left else "right", color=color)
    p.axes((-0.6, -0.4, -0.2, 0, 0.2), (), "saturation index of calcite in Big Spring", left=False, fx="{:.1f}")
