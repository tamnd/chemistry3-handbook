"""A3, Chapter 12: a short column that holds and lets go, a litre in a drop, the chain of recoveries, and burning."""

from _a3_12 import (
    ANALYTE,
    B,
    DISTURB,
    FINE,
    FULL,
    GREY,
    INK,
    NARROW,
    WATER,
    Plot,
    bars,
    card,
    dot,
    figure,
    model,
    np,
    page,
    rect,
    tint,
    words,
)

THIRD = "#7C3AED"
SAID = (("water", WATER), ("wash liquid", GREY), ("third liquid", THIRD))


def grains(x, y, w, h, r=0.17):
    """The middles of the grains of a layer with its lower left corner at (x, y)."""
    out, k, v = [], 0, y + r
    while v < y + h:
        u = x + r + (k % 2) * r
        while u <= x + w - r + 0.01:
            out.append((u, v))
            u += 2 * r
        v, k = v + 1.75 * r, k + 1
    return out


def tube(c, x, y, w=1.5, h=3.2, bed=(0.9, 1.0), liquid=None, level=2.9):
    """A short tube with its lower end at y and a layer of grains. Returns the middles of the grains."""
    a, b = x - w / 2, x + w / 2
    if liquid:
        rect(c, a, y + 0.55, b, y + level, tint(liquid, 0.86))
        rect(c, x - 0.13, y, x + 0.13, y + 0.55, tint(liquid, 0.86))
    g = grains(a, y + bed[0], w, bed[1])
    for u, v in g:
        c.circle((u, v), 0.16, fill="#F3E3C8", color=B, width=0.6)
    for v in (y + bed[0] - 0.05, y + bed[0] + bed[1] + 0.12):
        c.segment((a, v), (b, v), color=GREY, width=1.6)
    for s in (-1, 1):
        c.path([(x + s * w / 2, y + h), (x + s * w / 2, y + 0.55), (x + s * 0.13, y + 0.45), (x + s * 0.13, y)], color=INK, width=1.1)
    return g


def beaker(c, x, y, w, h, fill, level):
    rect(c, x - w / 2, y, x + w / 2, y + level, tint(fill, 0.86))
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color=INK, width=1.0)


def spread(rng, n, x0, x1, y0, y1, gap=0.32, taken=()):
    """n places in a rectangle that do not touch each other or the taken ones."""
    out = []
    for _ in range(20000):
        p = (rng.uniform(x0, x1), rng.uniform(y0, y1))
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > gap * gap for q in [*out, *taken]):
            out.append(p)
            if len(out) == n:
                return out
    raise ValueError("no room for all the dots")


@figure("a3-12-load-wash-let-go", size=(FULL, 2.9), kind="drawing",
        alt="Three short tubes with a layer of grains. Load: water with blue dots and hatched squares comes from above, and both are held by the grains. Wash: another liquid runs through, the squares are in the glass below and the dots are still on the grains. Let go: a third liquid runs through, and all the dots are together in a little liquid at the bottom of a small glass.")
def lwl(c):
    page(c, FULL, 2.9)
    model(c, 13.3, 7.05, "a drawing without sizes")
    rng = np.random.default_rng(5)
    on = [(0, 1), (2, 0), (1, 2), (3, 1), (2, 2), (0, 3)]
    for k, (name, x) in enumerate((("1. load", 2.2), ("2. wash", 6.7), ("3. let go", 11.2))):
        said, color = SAID[k]
        words(c, x - 1.7, 6.55, name, pos="right")
        words(c, x + 0.95, 5.3, said, pos="right", size=FINE)
        g = tube(c, x, 2.75, bed=(0.8, 1.25), liquid=color)
        row = {}
        for u, v in g:
            row.setdefault(round(v, 3), []).append((u, v))
        rows = [row[key] for key in sorted(row)]
        c.arrow((x, 6.55), (x, 5.95), color=color, width=1.4)
        if k < 2:
            for i, j in on[3 * (k == 0):]:
                dot(c, *rows[j][min(i, len(rows[j]) - 1)])
        if k == 0:
            for i, j in ((3, 3), (1, 0), (3, 2)):
                dot(c, *rows[j][min(i, len(rows[j]) - 1)], "disturbance")
            p = spread(rng, 6, x - 0.55, x + 0.55, 4.95, 5.5)
            for i, q in enumerate(p):
                dot(c, *q, "disturbance" if i % 2 else "analyte")
            beaker(c, x, 0.65, 1.8, 1.7, color, 1.2)
            words(c, x, 0.3, "poor in X", size=FINE)
        elif k == 1:
            beaker(c, x, 0.65, 1.8, 1.7, color, 0.8)
            for q in spread(rng, 6, x - 0.65, x + 0.65, 0.85, 1.25, 0.3):
                dot(c, *q, "disturbance")
            words(c, x, 0.3, "the company goes", size=FINE)
        else:
            beaker(c, x, 0.65, 1.0, 1.7, color, 0.7)
            for q in spread(rng, 6, x - 0.35, x + 0.35, 0.8, 1.25, 0.25):
                dot(c, *q)
            words(c, x, 0.3, "X in a small volume", size=FINE)


@figure("a3-12-hold-and-let-go", size=(FULL, 2.9), kind="particles",
        alt="Three short tubes with the same grains, eight blue dots and eight hatched squares. In the first liquid all sixteen sit on the grains. In the second one the dots sit on the grains and the squares are in the glass below. In the third one all are in the glass below.")
def hold(c):
    page(c, FULL, 2.9)
    model(c, 13.3, 7.05)
    rng = np.random.default_rng(8)
    for k, x in enumerate((2.2, 6.7, 11.2)):
        color = SAID[k][1]
        words(c, x, 6.5, f"liquid {k + 1}")
        g = tube(c, x, 2.95, w=2.1, bed=(0.75, 1.35), liquid=color, h=3.1, level=2.85)
        idx = rng.permutation(len(g))[:16]
        beaker(c, x, 0.65, 2.6, 2.0, color, 1.45)
        low = spread(rng, 16, x - 1.1, x + 1.1, 0.83, 1.92, 0.3)
        for i in range(16):
            what, held = ("analyte", k < 2) if i < 8 else ("disturbance", k < 1)
            dot(c, *(g[idx[i]] if held else low[i]), what)
        words(c, x, 0.3, ("both are held", "only X is held", "nobody is held")[k], size=FINE)


@figure("a3-12-litre-into-a-drop", size=(FULL, 2.7), kind="graph",
        alt="Two computed straight lines from the origin. The volume of water that was held goes from 0 to 1000 millilitres. At 1000 millilitres the upper line, for a recovery of 1, is at 500 times, and the lower one, for a recovery of 0.90, at 450 times.")
def litre(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.3, 1.25, 11.0, 6.1), (0, 1000), (0, 500))
    p.axes(range(0, 1001, 200), range(0, 501, 100), "water held by the grains, mL", "times as strong as before", grid=True)
    for r, name, dash, y in ((1.0, "$R = 1$", "dashed", 505), (0.9, "$R = 0.90$", "solid", 445)):
        p.points((0, 1000), (0, r * 500), ANALYTE, 1.5, dash)
        words(c, 11.15, p.v(y), name, ANALYTE, pos="right")
    words(c, p.u(640), p.v(90), "let go in 2 mL")


@figure("a3-12-chain-of-recoveries", size=(FULL, 2.6), kind="graph",
        alt="Four bars. At the start there are 100 percent of X, after holding 95, after the wash 85.5 and after letting go 83.8 percent.")
def chain(c):
    page(c, FULL, 2.6)
    model(c, 13.2, 6.3)
    v = [100, 95, 95 * 0.9, 95 * 0.9 * 0.98]
    assert [round(x, 1) for x in v] == [100, 95, 85.5, 83.8]
    f = (1.2, 1.15, 13.1, 5.6)
    p = bars(c, f, list(zip(("at the start", ("held by", "the grains"), ("still there", "after the wash"), ("let go", "at the end")), [round(x, 1) for x in v], strict=True)), 100, ylabel="X, percent", ticks=(0, 20, 40, 60, 80, 100), inside=True)
    for k, r in enumerate(("0.95", "0.90", "0.98")):
        x = p.u(k + 1)
        words(c, x, p.v(45), f"$\\times {r}$", DISTURB if r == "0.90" else INK, size=FINE)
        c.arrow((x - 0.55, p.v(37)), (x + 0.55, p.v(37)), color=DISTURB if r == "0.90" else GREY, width=1.1)


@figure("a3-12-burn-and-weigh", size=(FULL, 2.2), kind="apparatus",
        alt="A sketch in a row of boxes. Oxygen comes from the left into a hot tube with a small sample. The gas goes on through a first trap, which holds the water, and through a second one, which holds the carbon dioxide. Below the traps stands that each one is weighed before and after.")
def burn(c):
    page(c, FULL, 2.2)
    model(c, 13.3, 5.25, "a sketch without sizes")
    y = 3.1
    c.arrow((0.25, y), (2.2, y), color=WATER, width=1.5)
    words(c, 1.2, y + 0.35, "oxygen")
    card(c, 2.3, y - 0.75, 6.0, y + 0.75, INK, tint(DISTURB, 0.88), 1.0)
    words(c, 4.15, y + 1.1, "hot place")
    c.path([(3.75, y - 0.2), (3.85, y - 0.42), (4.45, y - 0.42), (4.55, y - 0.2)], color=INK, width=1.1)
    for u in (4.0, 4.15, 4.3):
        c.circle((u, y - 0.31), 0.08, fill=ANALYTE, color=ANALYTE, width=0.4)
    words(c, 4.15, y + 0.2, "sample", size=FINE)
    for x, gas, color in ((8.1, r"$\mathrm{H_2O}$", WATER), (11.2, r"$\mathrm{CO_2}$", B)):
        card(c, x - 0.95, y - 0.75, x + 0.95, y + 0.75, color, tint(color, 0.85), 1.1)
        words(c, x, y + 0.02, f"holds {gas}")
    words(c, 8.1, y + 1.1, "first trap")
    words(c, 11.2, y + 1.1, "second trap")
    for a, b in ((6.05, 7.1), (9.1, 10.2), (12.2, 13.1)):
        c.arrow((a, y), (b, y), color=GREY, width=1.3)
    c.path([(7.15, 2.1), (7.15, 1.85), (12.15, 1.85), (12.15, 2.1)], color=GREY, width=0.9)
    words(c, 9.65, 1.4, "weigh each trap before and after")
    words(c, 9.65, 0.9, "what it gained is the gas", "mutedtext")


@figure("a3-12-check-recovery", size=(NARROW, 1.9), kind="drawing",
        alt="A page of a notebook with two columns, step and micrograms of X. At the start 10.0, held by the grains 9.6, still there after the wash 6.9, let go at the end 6.7.")
def notebook(c):
    page(c, NARROW, 1.9)
    card(c, 1.6, 0.35, 10.5, 4.5, GREY, "#FFFDF5", 0.9)
    c.segment((2.5, 0.35), (2.5, 4.5), color=tint(DISTURB, 0.5), width=0.8)
    words(c, 2.8, 4.0, "step", "mutedtext", pos="right")
    words(c, 9.9, 4.0, "X, micrograms", "mutedtext", pos="left")
    for k, (a, b) in enumerate((("at the start", "10.0"), ("held by the grains", "9.6"), ("after the wash", "6.9"), ("let go at the end", "6.7"))):
        y = 3.2 - 0.7 * k
        c.segment((1.6, y + 0.38), (10.5, y + 0.38), color=tint(WATER, 0.7), width=0.5)
        words(c, 2.8, y, a, pos="right")
        words(c, 9.9, y, b, ANALYTE, pos="left")
