"""E4, Chapter 11, Section 4: the gas leaves and calcite grows, how much a water holds, a cave in four steps, two full waters that meet."""

from _e4_gwt import (
    AIR,
    BACK,
    BROWN,
    CA,
    CO,
    FULL,
    GAS,
    GREY,
    HCO,
    INK,
    KH,
    LABEL,
    LEAF,
    MARK,
    MASS,
    PALE,
    ROCK,
    SOIL,
    WATER,
    Plot,
    W,
    ball,
    blob,
    bold,
    calcium,
    card,
    crystal,
    drop,
    figure,
    full,
    gas,
    head,
    icicle,
    joints,
    lines,
    mixture,
    np,
    page,
    rain,
    rect,
    ring,
    smooth,
    ten,
    tint,
    tree,
    way,
    words,
)


@figure("e4-11-the-gas-leaves-the-stone-stays", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="The same drop on a stone three times. First it is full of gas. Then carbon dioxide leaves it. At the end the drop is as large as before, holds less gas, and has crystals of calcite at its edge.")
def gas_leaves(c):
    """E4, Chapter 11, fig:gwt-gas-leaves."""
    page(c, FULL, 2.6)
    r, y0 = 1.35, 1.9
    for k, x in enumerate((2.2, 6.73, 11.26)):
        rect(c, x - 1.95, 1.2, x + 1.95, y0, color=BROWN, fill=ROCK, width=1.0)
        dome = [(x + r * np.cos(a), y0 + 1.25 * r * np.sin(a)) for a in np.linspace(0, np.pi, 40)]
        c.polygon(dome, fill=tint(WATER, 0.72), color=WATER, width=1.4)
        for dx, dy in ((-0.78, 0.46), (0.78, 0.46), (0.0, 1.2), (0.0, 0.42))[: 4 if k < 2 else 1]:
            gas(c, x + (dx if k < 2 else 0.0), y0 + (dy if k < 2 else 0.8), 0.36)
        c.segment((x - 1.95, y0 + 1.25 * r), (x + 1.95, y0 + 1.25 * r), color=GREY, width=0.8, dash="dashed", layer=BACK)
    for dx, tx in ((-0.75, -1.35), (0.05, 0.1), (0.8, 1.4)):
        x = 6.73
        way(c, (x + dx, y0 + 1.75 - 0.25 * abs(dx)), (x + tx, 4.5), color=GAS, width=1.4)
        gas(c, x + tx, 4.93, 0.36)
    for s in (-1, 1):
        for d, z in ((1.42, 0.24), (1.08, 0.2)):
            crystal(c, 11.26 + s * d, y0 + 0.14, z, k=0.25, layer=MARK)
    words(c, 11.26, 4.3, "just as large", color=GREY)
    c.segment((11.26, 4.1), (11.26, y0 + 1.25 * r + 0.08), color=GREY, width=0.8)
    for x, name in ((2.2, "full of gas and ions"), (6.73, "the gas leaves"), (11.26, "calcite at the edge")):
        bold(c, x, 0.65, name)
    words(c, 0.25, 6.1, "moist air: no water dries", pos="right", color=WATER)


@figure("e4-11-three-views-a-drop-builds", size=(FULL, 3.0), aspect="auto", kind="three-views",
        alt="Three cards. What you see: a drop hangs at the tip of a stone from the roof. What the ions do: a calcium ion and hydrogencarbonate ions at the surface of calcite, and a molecule of carbon dioxide that leaves. What you write: a calcium ion and two hydrogencarbonate ions give calcium carbonate, carbon dioxide and water.")
def three_views(c):
    """E4, Chapter 11, fig:gwt-three-views."""
    page(c, FULL, 3.0)
    w, gap = 4.1, 0.38
    x = [0.2 + k * (w + gap) for k in range(3)]
    for k, name in enumerate(("what you see", "what the ions do", "what you write")):
        card(c, x[k], 0.25, x[k] + w, 7.35, color=PALE, width=1.2)
        bold(c, x[k] + w / 2, 6.85, name)
    a = x[0]
    rect(c, a + 0.25, 5.75, a + w - 0.25, 6.4, color=None, fill=ROCK)
    c.segment((a + 0.25, 5.75), (a + w - 0.25, 5.75), color=BROWN, width=1.0)
    for dx, h, b in ((0.75, 1.0, 0.35), (2.05, 2.6, 0.72), (3.3, 1.5, 0.42)):
        icicle(c, a + dx, 5.75, h, b)
    drop(c, a + 2.05, 2.62, 0.34)
    lines(c, a + 0.4, 1.35, ["a drop at the tip", "of a hanging stone"], step=0.5)
    b = x[1]
    rect(c, b + 0.25, 1.75, b + w - 0.25, 5.1, color=None, fill=tint(WATER, 0.80), layer=BACK)
    c.segment((b + 0.25, 5.1), (b + w - 0.25, 5.1), color=WATER, width=1.2)
    for j in range(5):
        for i in range(2):
            ball(c, b + 0.58 + 0.735 * j, 1.95 - 0.62 * i + 0.1, 0.31, BROWN if (i + j) % 2 else LEAF, "", k=0.35)
    ball(c, b + 1.0, 3.35, 0.42, BROWN, CA)
    ball(c, b + 2.6, 2.95, 0.52, LEAF, HCO)
    ball(c, b + 1.95, 4.25, 0.52, LEAF, HCO)
    way(c, (b + 1.0, 2.88), (b + 1.0, 2.42), color=BROWN)
    gas(c, b + 3.35, 4.1, 0.38)
    way(c, (b + 3.35, 4.55), (b + 3.35, 6.05), color=GAS, width=1.6)
    words(c, b + 0.35, 5.5, "air", pos="right", color=GREY)
    words(c, b + w / 2, 0.75, "calcite")
    d = x[2] + w / 2
    for y, t, color in ((5.6, "Ca$^{2+}$ + 2 HCO$_3^-$", INK), (4.0, "CaCO$_3$", BROWN), (3.3, "+ CO$_2$", GAS), (2.6, "+ H$_2$O", WATER)):
        words(c, d, y, t, color=color)
    way(c, (d, 5.2), (d, 4.4), width=1.6)
    lines(c, d, 1.6, ["the gas goes,", "the stone follows"], step=0.5, pos="center", color=GREY)


@figure("e4-11-calcite-against-gas", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Calcium in milligrams per litre against the pressure of carbon dioxide from 0 to 0.12 bar. The curve climbs steeply at first and then bends over. Four rings: open air 19.6, a soil with 0.010 bar 56, a richer soil with 0.030 bar 80, the richest with 0.10 bar 120.")
def against_gas(c):
    """E4, Chapter 11, fig:gwt-calcite-gas."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.3, 1.3, 12.9, 6.6), (0, 0.12), (0, 140))
    mg = lambda q: 1e3 * MASS["Ca"] * calcium(q)  # noqa: E731
    xs = 0.12 * np.linspace(0, 1, 200) ** 3
    p.points(xs, [mg(max(v, 1e-12)) for v in xs], color=BROWN, width=2.2)
    p.axes((0, 0.02, 0.04, 0.06, 0.08, 0.10, 0.12), (0, 20, 40, 60, 80, 100, 120, 140), "pressure of carbon dioxide, bar", "calcium in water full of calcite, mg/L", fx=lambda v: "0" if not v else f"{v:.2f}")
    for q, y, name in ((AIR, 19.6, "open air: 19.6"), (0.010, 56, "a soil: 56"), (0.030, 80, "a richer soil: 80"), (0.10, 120, "the richest that is common: 120")):
        assert abs(mg(q) - y) < 0.7
        u, v = p.at(q, mg(q))
        ring(c, (u, v), BROWN)
        words(c, u + (0.25 if q < 0.05 else 0.0), v - (0.1 if q < 0.001 else 0.4 if q < 0.05 else 0.7), name, pos="right" if q < 0.05 else "center")


STEPS = (["Rain takes up", "gas in the soil."], ["The water eats", "the walls of", "a thin crack."], ["The crack is a", "cave. The water", "table sinks."], ["Fresh air comes", "in. Now drops", "build stone."])


@figure("e4-11-a-cave-in-four-steps", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Four pictures of one hill of limestone, cut open. One: rain falls, and the water takes up carbon dioxide in the soil and enters a thin crack. Two: the crack is wider and full of water. Three: it has become a cave, and the water table sinks in it. Four: the cave is full of air, gas leaves the drops, and stones hang from the roof and stand on the floor.")
def cave(c):
    """E4, Chapter 11, fig:gwt-cave."""
    page(c, FULL, 3.4)
    w, gap, lo, top = 3.06, 0.273, 2.3, 7.0
    for k in range(4):
        x = 0.2 + k * (w + gap)
        m = x + w / 2
        rect(c, x, lo, x + w, top, color=None, fill=tint(BROWN, 0.78), layer=BACK)
        joints(c, x, lo, x + w, top - 0.85, bed=0.8, block=1.3, seed=4)
        rect(c, x, top - 0.85, x + w, top, color=None, fill=tint(SOIL, 0.45), layer=BACK)
        c.segment((x, top), (x + w, top), color=SOIL, width=1.4)
        head(c, x + 0.3, 1.75, k + 1)
        lines(c, x + 0.72, 1.75, STEPS[k], step=0.48)
        tree(c, x + 0.5, top, 0.9)
        crack = [(m, top - 0.1), (m - 0.1, 5.8), (m + 0.12, 4.9), (m - 0.05, 4.0), (m + 0.1, 3.1), (m, lo + 0.05)]
        if k == 0:
            c.path(crack, color=WATER, width=1.6, layer=MARK)
            rain(c, x + 1.2, x + w - 0.1, 7.35, 8.0, step=0.4)
            for dx in (0.95, 2.15):
                gas(c, x + dx, top - 0.43, 0.36)
        elif k == 1:
            sides = [(px - d, py) for (px, py), d in zip(crack, (0.03, 0.10, 0.24, 0.28, 0.22, 0.12), strict=True)] + [(px + d, py) for (px, py), d in zip(crack, (0.03, 0.10, 0.24, 0.28, 0.22, 0.12), strict=True)][::-1]
            c.polygon(sides, fill=tint(WATER, 0.40), color=WATER, width=1.0, layer=MARK)
            for y in (4.85, 3.9):
                way(c, (m + 0.45, y), (m + 1.05, y), color=INK)
                way(c, (m - 0.45, y), (m - 1.05, y), color=INK)
        else:
            c.path(crack[:3], color=WATER, width=1.4, layer=MARK)
            hall = [(m - 1.2, 3.1), (m - 1.25, 4.0), (m - 0.85, 4.85), (m + 0.1, 5.15), (m + 0.95, 4.8), (m + 1.25, 3.9), (m + 1.2, 3.1), (m + 0.6, 2.75), (m - 0.6, 2.75)]
            c.polygon(hall, fill="white", color=INK, width=1.2, layer=MARK)
            if k == 2:
                c.polygon([(m - 1.24, 3.85), (m + 1.25, 3.85), (m + 1.2, 3.1), (m + 0.6, 2.75), (m - 0.6, 2.75), (m - 1.2, 3.1)], fill=tint(WATER, 0.40), color=WATER, width=1.0, layer=MARK)
                c.segment((m - 0.93, 4.7), (m + 1.02, 4.7), color=WATER, width=1.0, dash="dashed", layer=MARK)
                way(c, (m, 4.62), (m, 3.95), color=WATER, width=1.6)
            else:
                c.polygon([(m + 1.1, 3.15), (x + w, 3.15), (x + w, 3.75), (m + 1.1, 3.75)], fill="white", color=None, layer=MARK)
                for y in (3.15, 3.75):
                    c.segment((m + 1.22, y), (x + w, y), color=INK, width=1.2, layer=LABEL)
                way(c, (x + w - 0.02, 3.45), (m + 0.75, 3.45), color=INK, width=1.6, layer=LABEL)
                words(c, m + 0.88, 3.78, "air")
                roof = lambda u: float(np.interp(u - m, (-1.25, -0.85, 0.1, 0.95, 1.25), (4.0, 4.85, 5.15, 4.8, 3.9)))  # noqa: E731
                for dx, h, b in ((-0.62, 0.75, 0.26), (-0.05, 1.0, 0.32), (0.62, 0.45, 0.22)):
                    u0, u1 = m + dx - b / 2, m + dx + b / 2
                    c.polygon([(u0, roof(u0)), (m + dx, roof(m + dx) - h), (u1, roof(u1))], fill=tint(BROWN, 0.4), color=BROWN, width=0.9, layer=LABEL)
                for dx, h, b in ((-0.5, 0.35, 0.32), (-0.05, 0.6, 0.4)):
                    c.polygon([(m + dx - b / 2, 2.76), (m + dx, 2.76 + h), (m + dx + b / 2, 2.76)], fill=tint(BROWN, 0.4), color=BROWN, width=0.9, layer=LABEL)
                c.circle((m - 0.05, 3.9), 0.07, color=WATER, fill=WATER, layer=LABEL)


def _curve(x):
    """Calcium in mmol/L of a full water with the free gas x in mmol/L."""
    return 1e3 * full(x / 1e3)


@figure("e4-11-two-full-waters-mix", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Calcium against dissolved carbon dioxide, both in millimoles per litre. The curve of the full waters bends over. Water A with 0.10 of gas and 0.93 of calcium and water B with 3.39 and 2.99 lie on it. The straight line between them runs under the curve. From the half mixture an arrow leads up and to the left to the curve.")
def mix(c):
    """E4, Chapter 11, fig:gwt-mix."""
    page(c, FULL, 3.1)
    p = Plot(c, (1.2, 1.3, 12.9, 7.1), (0, 4), (0, 3.5))
    xs = 4 * np.linspace(0, 1, 200) ** 3
    p.field([(float(v), _curve(max(float(v), 1e-9))) for v in xs] + [(4, 0)], tint(WATER, 0.88))
    p.points(xs, [_curve(max(float(v), 1e-9)) for v in xs], color=BROWN, width=2.2)
    a, b, m = mixture(0.0), mixture(1.0), mixture(0.5)
    assert abs(a[1] - a[2]) < 1e-9 and abs(b[1] - b[2]) < 1e-9 and round(100.087 * (m[4] - m[1])) == 29
    assert abs(1e3 * KH * 0.10 - b[0]) < 1e-9
    p.line(a[:2], b[:2], color=INK, width=1.4, dash="dashed")
    p.line((m[0], 0), m[:2], color=GREY, width=0.7, dash="dashed")
    p.ring(*a[:2], INK)
    bold(c, p.at(0, 0)[0] + 0.62, p.at(0, a[1])[1] - 0.38, "A")
    p.ring(*b[:2], INK)
    bold(c, p.at(b[0], 0)[0] + 0.12, p.at(0, b[1])[1] - 0.42, "B")
    way(c, p.at(*m[:2]), p.at(m[0] - (m[4] - m[1]), m[4]), color=WATER, width=2.0)
    p.ring(*m[:2], INK)
    p.text(m[0] + 0.1, m[1] - 0.15, "one litre of each: 196 mg of calcite", pos="right")
    p.text(1.35, 2.62, "after the meal: 225 mg", pos="left", color=WATER)
    c.segment(p.at(1.36, 2.55), p.at(m[0] - 0.3, m[4] + 0.05), color=GREY, width=0.7)
    p.text(2.6, 3.05, "full of calcite", pos="left", color=BROWN)
    p.text(3.9, 0.35, "under the curve: hungry", pos="left", color=WATER)
    p.axes((0, 1, 2, 3, 4), (0, 1, 2, 3), "free carbon dioxide in the water, mmol/L", "calcium, mmol/L")


PLACES = (["water from the soil", "in a crack"], ["the crack opens into", "a cave with fresh air"], ["two full waters with", "different gas meet in", "a closed crack"], ["a full water flows from", "warm into cold rock,", "its gas cannot leave"])


@figure("e4-11-check-dissolve-or-build", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A hill cut open with four numbered places. One: water from the soil in a crack. Two: the crack opens into a cave with fresh air. Three: two full waters with different gas meet in a closed crack. Four: a full water flows from warm rock into cold rock, and its gas cannot leave.")
def dissolve_or_build(c):
    """E4, Chapter 11, fig:gwt-check-dissolve."""
    page(c, FULL, 2.9)
    x1 = 7.7
    hill = [(0.2, 5.2), (1.2, 6.2), (2.6, 6.75), (4.2, 6.5), (5.4, 5.7), (6.3, 4.4), (6.9, 3.4), (x1, 3.1)]
    c.polygon([(0.2, 0.3)] + hill + [(x1, 0.3)], fill=tint(BROWN, 0.80), color=None, layer=BACK)
    c.polygon([(u, v - 0.4) for u, v in hill] + hill[::-1], fill=tint(SOIL, 0.45), color=None, layer=BACK)
    c.path(hill, color=SOIL, width=1.4)
    c.path(smooth([(3.4, 6.35), (3.5, 5.6), (3.9, 5.0), (4.3, 4.4)]), color=WATER, width=2.0, layer=MARK)
    c.polygon([(3.9, 3.35), (3.95, 4.05), (4.4, 4.5), (5.3, 4.4), (6.38, 4.25), (6.75, 3.65), (5.6, 3.4)], fill="white", color=INK, width=1.1, layer=MARK)
    c.path(smooth([(1.5, 5.9), (1.45, 4.6), (1.9, 3.4), (2.4, 2.75)]), color=WATER, width=2.0, layer=MARK)
    c.path(smooth([(0.5, 4.3), (0.85, 3.3), (1.6, 2.9), (2.4, 2.75)]), color=WATER, width=2.0, layer=MARK)
    c.path(smooth([(2.4, 2.75), (3.0, 2.3), (4.2, 1.9), (5.6, 1.75)]), color=WATER, width=2.0, layer=MARK)
    way(c, (5.6, 1.75), (7.2, 1.7), color=WATER, width=2.0)
    words(c, 3.1, 1.35, "warm", color=GAS)
    words(c, 6.6, 1.2, "cold", color=WATER)
    for k, (x, y) in enumerate(((3.15, 5.35), (5.2, 3.9), (2.45, 3.3), (4.7, 2.35))):
        head(c, x, y, k + 1)
    y = 6.75
    for k, text in enumerate(PLACES):
        head(c, 8.4, y, k + 1)
        lines(c, 8.85, y, text, step=0.46)
        y -= 0.46 * len(text) + 0.32
