"""E3, Chapter 1, Sections 5 and 6 and the end: ice in ice cream, crystals, sugar as a glass, the lab, a problem and the summary."""

from _e3_01 import *

W = 2.54 * FULL


def flake(c, x, y, r, color=WATER, fill=ICE):
    """A crystal of ice with six arms, as wide as 2 r."""
    ring = []
    for k in range(12):
        t = math.radians(30 * k)
        q = r if k % 2 == 0 else 0.62 * r
        ring.append((x + q * math.cos(t), y + q * math.sin(t)))
    c.polygon(ring, color=color, fill=fill, width=0.9)


@figure("e3-01-ice-takes", size=(FULL, 2.6), kind="particles",
        alt="Three vessels with the same six rings of sugar. At first there are 48 balls of water around them. Then a block of ice has taken 24 balls, and then 36. The rings of sugar stand closer and closer in the rest of the liquid.")
def takes(c):
    page(c, FULL, 2.6)
    w = (W - 0.8) / 3
    rng = np.random.default_rng(21)
    for k, (name, ice) in enumerate((("no ice yet", 0), ("half is ice", 24), ("three quarters are ice", 36))):
        a = k * (w + 0.4)
        c.path([(a, 6.0), (a, 0.8), (a + w, 0.8), (a + w, 6.0)], color=INK, width=1.6)
        rows = ice // 12
        top = 5.6
        edge = top - 0.62 * rows * 1.45
        if ice:
            c.polygon([(a + 0.06, edge), (a + w - 0.06, edge), (a + w - 0.06, top), (a + 0.06, top)], fill=ICE, color=WATER, width=1.0, layer=BACK)
            n = 6
            m = ice // n
            for i in range(m):
                for j in range(n):
                    disc(c, a + 0.4 + (w - 0.8) * j / (n - 1) + (0.09 if i % 2 else -0.09), top - 0.22 - (top - edge - 0.44) * i / (m - 1), 0.12, k=0.7)
        for u, v, r in place(rng, (0.08, 0.85, w - 0.08, edge - 0.04), [0.27] * 6 + [0.12] * (48 - ice), 0.06):
            (sweet if r > 0.2 else disc)(c, a + u, v, r)
        words(c, a + w / 2, 0.4, name)


@figure("e3-01-liquid-left", size=(FULL, 2.8), kind="graph",
        alt="The grams of liquid water, of 62 g, against the temperature from 0 to minus 20 °C. The line is flat to minus 1.75 °C and then falls: 18.1 g at minus 6 °C, 9.1 g at minus 12 °C, 6.0 g at minus 18 °C.")
def left(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.3, 1.3, W - 0.5, 6.1), (0, 20), (0, 70))
    p.axes((0, 4, 8, 12, 16, 20), (0, 20, 40, 60), "temperature in °C", "liquid water in g", fx=lambda t: "0" if t == 0 else f"-{t:g}")
    x = np.linspace(0, 20, 800)
    p.points(x, [liquid(-t) for t in x], WATER, 1.9)
    for t, side in ((1.751, "right"), (6, "right"), (12, "above"), (18, "above")):
        v = liquid(-t)
        p.dots((t,), (v,), 2.0, WATER)
        if t < 2:
            p.text(t + 0.35, v + 0.5, "the first ice at $-$1.75 °C", pos="right", size=FINE)
        else:
            p.text(t + 0.1, v + 4.5, f"{v:.1f} g", pos="right", size=FINE)
    p.text(9.8, 52, "20 g of sugar in 62 g of water", size=FINE, color=GREY, pos="right")
    p.text(9.8, 45.5, "computed with the simple law", size=FINE, color=COMPUTED, pos="right")


@figure("e3-01-crystals", size=(FULL, 2.7), kind="drawing",
        alt="Two pieces of plant tissue with six cells each. After fast freezing each cell holds many small crystals of ice and the walls are whole. After slow freezing a few large crystals stand between the cells and through the walls, and press the walls in.")
def crystals(c):
    page(c, FULL, 2.7)
    rng = np.random.default_rng(5)
    for k, name in enumerate(("frozen fast: many small crystals", "frozen slowly: few large crystals")):
        a = 0.3 + k * 6.9
        s = 1.95
        for i in range(3):
            for j in range(2):
                x, y = a + s * i, 1.2 + s * j * 1.12
                c.rounded_rect(x + 0.05, y + 0.05, x + s - 0.05, y + 1.12 * s - 0.05, 0.3, color="#4D7C0F", width=1.7, fill="#F7FEE7", layer=FILL)
                if not k:
                    for u, v, r in place(rng, (0.13, 0.13, s - 0.13, 1.12 * s - 0.13), [0.12] * 14, 0.1):
                        flake(c, x + u, y + v, r)
        if k:
            for u, v, r in ((s, 1.12 * s, 0.98), (2 * s + 0.1, 0.9, 0.62), (0.75, 0.7, 0.42), (2 * s + 0.75, 1.12 * s + 1.2, 0.55), (0.55, 1.12 * s + 1.35, 0.33)):
                flake(c, a + u, 1.2 + v, r)
        words(c, a + 1.5 * s, 0.5, name)


@figure("e3-01-check-freezer", size=(FULL, 2.6), kind="graph",
        alt="A graph of the grams of ice, of 62 g of water, against the temperature from 0 to minus 20 °C with a fine grid. The curve begins at minus 1.75 °C and climbs steeply, and then more slowly.")
def freezer(c):
    page(c, FULL, 2.6)
    p = Plot(c, (1.3, 1.3, W - 0.5, 5.6), (0, 20), (0, 60))
    for t in range(0, 21, 2):
        p.upright(t, color="#D1D5DB", width=0.5, dash="solid")
    for g in range(0, 61, 10):
        p.level(g, color="#D1D5DB", width=0.5, dash="solid")
    p.axes(range(0, 21, 2), range(0, 61, 10), "temperature in °C", "ice in g", fx=lambda t: "0" if t == 0 else f"-{t:g}")
    x = np.linspace(0, 20, 800)
    p.points(x, [62 - liquid(-t) for t in x], COMPUTED, 1.9)


@figure("e3-01-glass", size=(FULL, 2.9), kind="graph",
        alt="The glass transition of malt sugar against its water, in g per 100 g. It falls from 95 °C for the dry sugar to 52 °C at 3 g, 30 °C at 5 g and minus 9 °C at 10 g. A dashed line at 25 °C crosses the curve at 5.6 g. Below the curve is glass, above it a sticky syrup.")
def softens(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.3, W - 0.4, 6.3), (0, 10), (-20, 100))
    p.axes((0, 2, 4, 6, 8, 10), (-20, 0, 20, 40, 60, 80, 100), "water in g per 100 g of the sweet", "glass transition in °C")
    w = np.linspace(0, 10, 300)
    v = np.array([glass(u / 100) for u in w])
    c.polygon([p.at(0, -20)] + [p.at(a, b) for a, b in zip(w, v, strict=True)] + [p.at(10, -20)], fill=tint(SUGAR, 0.85), color=None, layer=BACK)
    p.points(w, v, SUGAR, 2.0)
    p.level(25, color=PROTEIN, width=1.1)
    p.text(9.9, 31, "a room at 25 °C", color=PROTEIN, pos="left", size=FINE)
    p.dots((0, 3, 5), [glass(u) for u in (0, 0.03, 0.05)], 2.0, SUGAR)
    p.text(0.25, 97, "95 °C", pos="right", size=FINE)
    p.text(3.25, glass(0.03) + 3, "52 °C", pos="right", size=FINE)
    p.text(2.0, 5, "a glass: hard and dry", size="")
    p.text(7.2, 72, "a syrup: soft and sticky", size="")


@figure("e3-01-sticky", size=(FULL, 2.6), kind="drawing",
        alt="A boiled sweet in dry air and in damp air, each with a round window on its skin. In dry air the rings of sugar stand close with one ball of water. In damp air the outer rings have many balls of water between them, they stand apart, and the skin is a thin layer of syrup.")
def sticky(c):
    page(c, FULL, 2.6)
    for k, name in enumerate(("in dry air", "in damp air")):
        a = k * 6.9
        x, y = a + 1.5, 2.9
        if k:
            c.circle((x, y), 1.05, color=WATER, fill=tint(WATER, 0.75), width=1.0)
        c.circle((x, y), 0.9, color=PROTEIN, fill="#FDA4AF", width=1.5)
        for s in (-1, 1):
            c.polygon([(x + 0.88 * s, y), (x + 1.4 * s, y + 0.4), (x + 1.4 * s, y - 0.4)], color=PROTEIN, fill="#FECDD3", width=1.1)
        X, Y, R = a + 4.9, 3.4, 1.65
        c.segment((x + 0.55, y + 0.72), (X - 1.1, Y + 1.22), color=GREY, width=0.8)
        c.segment((x + 0.75, y + 0.5), (X - 1.45, Y - 0.78), color=GREY, width=0.8)
        c.circle((X, Y), R, color=INK, fill="white", width=1.2)
        for row in range(4):
            gap = 0.12 * max(0, row - 1) if k else 0
            for m in range(6):
                u, v = -1.3 + 0.52 * m + (0.26 if row % 2 else 0), -1.2 + 0.46 * row + gap
                if math.hypot(u, v) < R - 0.3:
                    sweet(c, X + u, Y + v, 0.24)
        spots = ((0.1, -0.02),) if not k else ((-1.05, 0.0), (-0.52, 0.03), (0.0, 0.0), (0.53, 0.03), (1.08, 0.0), (-0.8, 0.52), (-0.27, 0.72), (0.27, 0.72), (0.8, 0.52), (-0.52, 0.82), (0.0, 0.85), (0.53, 0.82), (-0.2, 1.3), (0.6, 1.2))
        for u, v in spots:
            disc(c, X + u, Y + v, 0.1)
        if k:
            c.arrow((X - 0.2, Y + 1.24), (X - 0.12, Y + 0.95), color=WATER, width=1.0)
        words(c, a + 3.2, 0.7, name)


@figure("e3-01-lab", size=(FULL, 2.6), kind="drawing",
        alt="Two clear plastic cups with slices of cucumber, each on a pocket scale. The left one is plain, the right one has grains of salt on the slices. The scales show a question mark. A clock has marks at 10, 20 and 30 minutes.")
def lab(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(8)
    for k, name in enumerate(("100 g of slices", "100 g of slices and 2 g of salt")):
        x = 2.9 + 5.0 * k
        c.path([(x - 1.65, 4.3), (x - 1.3, 2.15), (x + 1.3, 2.15), (x + 1.65, 4.3)], color=INK, width=1.4)
        for u, v in ((-0.95, 0.75), (-0.35, 0.45), (0.3, 0.5), (0.95, 0.8), (-0.6, 1.2), (0.0, 1.05), (0.6, 1.25)):
            c.circle((x + u, 2.35 + v), 0.42, color="#4D7C0F", fill="#ECFCCB", width=1.6)
            for t in range(0, 360, 72):
                c.point((x + u + 0.18 * math.cos(math.radians(t)), 2.35 + v + 0.18 * math.sin(math.radians(t))), color="#65A30D", r=0.7)
        if k:
            for u, v in rng.uniform((-1.1, 0.5), (1.1, 1.75), (34, 2)):
                c.polygon([(x + u, 2.35 + v), (x + u + 0.07, 2.35 + v), (x + u + 0.07, 2.42 + v), (x + u, 2.42 + v)], color=INK, fill="white", width=0.5)
        c.rounded_rect(x - 1.3, 1.45, x + 1.3, 2.05, 0.1, color=INK, fill="#E5E7EB", width=1.2)
        c.rounded_rect(x - 0.55, 1.56, x + 0.55, 1.94, 0.05, color=INK, fill="white", width=0.8)
        words(c, x, 1.75, "? g", size=FINE)
        words(c, x, 0.9, name, size=FINE)
        words(c, x, 0.4, "LAB, do not eat, do not drink", size=FINE, color=PROTEIN)
    x, y, r = 11.9, 4.0, 1.0
    c.circle((x, y), r, color=INK, fill="white", width=1.5)
    for m in range(0, 60, 5):
        t = math.radians(90 - 6 * m)
        q = 0.8 if m in (10, 20, 30) else 0.9
        c.segment((x + q * math.cos(t), y + q * math.sin(t)), (x + r * math.cos(t), y + r * math.sin(t)), color=PROTEIN if m in (10, 20, 30) else INK, width=1.8 if m in (10, 20, 30) else 0.7)
    for m in (10, 20, 30):
        t = math.radians(90 - 6 * m)
        words(c, x + 0.56 * math.cos(t), y + 0.56 * math.sin(t), str(m), size=FINE, color=PROTEIN)
    words(c, x, 2.6, "weigh at 10,", size=FINE)
    words(c, x, 2.18, "20 and 30 min", size=FINE)


@figure("e3-01-problem-jams", size=(FULL, 2.7), kind="graph",
        alt="Computed water activity of sugar and water against the percent of sucrose by mass from 0 to 65. The curve goes from 1 to 0.863 at 65 percent. Dashed lines show the limit 0.92 for Listeria and 0.94 for Salmonella. The curve crosses 0.94 near 48 percent and 0.92 near 54 percent.")
def jams(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.4, 1.3, W - 3.0, 5.9), (0, 70), (0.85, 1.0))
    for t in range(0, 71, 10):
        p.upright(t, color="#E5E7EB", width=0.5, dash="solid")
    for g in (0.85, 0.90, 0.95, 1.0):
        p.level(g, color="#E5E7EB", width=0.5, dash="solid")
    p.axes(range(0, 71, 10), (0.85, 0.90, 0.95, 1.0), "sucrose in g per 100 g", "water activity", fy="{:.2f}")
    p.curve(lambda s: np.array([norrish(syrup(u, 100 - u)) for u in s]), 0.01, 65, color=SUGAR, width=1.9)
    p.dots((65,), (norrish(syrup(65, 35)),), 2.0, SUGAR)
    for a, name in ((0.94, r"\textit{Salmonella} 0.94"), (0.92, r"\textit{Listeria} 0.92")):
        p.level(a, color=PROTEIN, width=1.0)
        p.text(71, a, name, color=PROTEIN, pos="right", size=FINE)


@figure("e3-01-two-foods", size=(FULL, 2.2), kind="drawing",
        alt="A closed tin with two foods in it: raisins with 15.5 g of water in 100 g and a water activity of 0.55, and crisp flakes with 5 g of water and a water activity of 0.30. A question mark stands on an arrow with two heads between them.")
def tin(c):
    page(c, FULL, 2.2)
    c.rounded_rect(1.0, 0.8, W - 1.0, 4.7, 0.3, color=INK, width=2.2, fill="#F9FAFB", layer=FILL)
    c.rounded_rect(0.8, 4.7, W - 0.8, 5.15, 0.12, color=INK, width=1.6, fill="#9CA3AF")
    rng = np.random.default_rng(2)
    for k in range(13):
        x, y = 2.1 + 0.62 * (k % 5) + rng.uniform(-0.1, 0.1), 1.25 + 0.42 * (k // 5)
        c.polygon([(x + 0.27 * (1 + 0.12 * math.sin(4 * t)) * math.cos(t), y + 0.2 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 24)], color="#4C1D95", fill="#7C3AED", width=1.0)
    for k in range(13):
        x, y = 8.6 + 0.66 * (k % 5) + rng.uniform(-0.1, 0.1), 1.25 + 0.42 * (k // 5)
        a = rng.uniform(-0.4, 0.4)
        c.path([(x - 0.3, y - 0.08 + a * 0.3), (x - 0.1, y + 0.13), (x + 0.14, y + 0.02 - a * 0.2), (x + 0.32, y + 0.14)], color=SUGAR, width=3.0, smooth=True)
    for x, n, w, a in ((3.4, "raisins", "15.5 g of water in 100 g", "0.55"), (9.95, "crisp flakes", "5 g of water in 100 g", "0.30")):
        words(c, x, 3.95, n)
        words(c, x, 3.5, w, size=FINE, color=WATER)
        words(c, x, 3.08, f"water activity {a}", size=FINE, color=PROTEIN)
    c.arrow((5.95, 1.7), (7.75, 1.7), color=WATER, width=1.7, both=True)
    words(c, 6.85, 2.15, "?", color=WATER)


@figure("e3-01-summary", size=(FULL, 2.6), kind="drawing",
        alt="Four steps in a row. A gauge over a food shows the pressure p. Divided by the pressure over pure water it gives a point on the scale of water activity. The point stands against the limit of a microbe on a line. The last picture is a jar with a hook for held off and a second jar with a question what else stops it.")
def summary(c):
    page(c, FULL, 2.6)
    w = 2.95
    heads = ("measure the air", "divide", "look at the line", "ask what is missing")
    for k, h in enumerate(heads):
        a = k * (w + 0.55)
        card(c, a, 0.9, a + w, 5.5)
        words(c, a + w / 2, 5.95, h, size=FINE)
        if k < 3:
            c.arrow((a + w + 0.06, 3.2), (a + w + 0.5, 3.2), color=INK, width=1.6)
    x = w / 2
    c.polygon([(x - 0.9, 1.4), (x + 0.9, 1.4), (x + 1.05, 2.1), (x - 1.05, 2.1)], color=INK, fill="#FDA4AF", width=1.2)
    for u, v in ((-0.8, 2.9), (0.2, 2.6), (0.9, 3.2), (-0.2, 3.6), (-0.9, 4.2), (0.6, 4.4)):
        disc(c, x + u, v, 0.12)
    words(c, x, 5.05, "$p$", color=PROTEIN)
    x += w + 0.55
    c.text((x, 3.4), r"$a_\mathrm{w} = \dfrac{p}{p_0}$", size="large")
    words(c, x, 1.6, "pure water: 1", size=FINE, color=WATER)
    x += w + 0.55
    for v, u, col in ((4.4, 0.35, PROTEIN), (3.6, 0.1, PROTEIN), (2.8, -0.55, "#4D7C0F")):
        c.polygon([(x + u, v - 0.18), (x + 1.2, v - 0.18), (x + 1.2, v + 0.18), (x + u, v + 0.18)], color=col, fill=tint(col, 0.6), width=0.9)
    c.segment((x - 0.2, 1.9), (x - 0.2, 5.0), color=SUGAR, width=1.6, dash="dashed")
    words(c, x - 0.2, 1.55, "the food", size=FINE, color=SUGAR)
    x += w + 0.55
    lines(c, x - 1.25, 4.5, ("cold?", "acid?", "salt?", "heat?", "a closed lid?"), 0.62)
