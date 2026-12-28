"""E3, Chapter 1, opening and Section 1: the plate, the three views, honey and milk, and foods with the same percent of water."""

from _e3 import FOOD
from _e3_01 import *

W = 2.54 * FULL
GREEN = "#4D7C0F"


@figure("e3-01-opening-plate", size=(FULL, 3.4), kind="drawing",
        alt="A plate with a steak, chips and a salad with dressing. Thin lines lead to four round windows. The steak shows red coils of protein and drops of water, the chips show ochre rings of starch and a yellow chain of fat, the salad shows drops of water, and the dressing shows yellow chains of fat beside a drop.")
def opening(c):
    page(c, FULL, 3.4)
    x, y = W / 2, 4.3
    for r, f in ((2.75, "white"), (2.05, "#F9FAFB")):
        c.circle((x, y), r, color=GREY, fill=f, width=1.2, layer=BACK)
    c.polygon([(x - 1.65, y + 0.2), (x - 1.3, y + 1.15), (x - 0.4, y + 1.45), (x + 0.25, y + 1.0), (x + 0.1, y + 0.3), (x - 0.7, y - 0.05)], color="#7C2D12", fill="#B45309", width=1.4, smooth=True)
    for k in range(4):
        c.segment((x - 1.35 + 0.35 * k, y + 0.25 + 0.02 * k), (x - 0.95 + 0.35 * k, y + 1.1), color="#7C2D12", width=1.4)
    for u, v, t in ((0.45, 0.05, 20), (0.75, 0.35, 60), (1.1, -0.05, 100), (0.7, -0.4, 150), (1.35, 0.45, 35), (0.2, -0.45, 75)):
        a, d, e = math.radians(t), 0.42, 0.11
        p = lambda s, w: (x + u + s * math.cos(a) - w * math.sin(a), y + v + s * math.sin(a) + w * math.cos(a))  # noqa: B023
        c.polygon([p(-d, -e), p(d, -e), p(d, e), p(-d, e)], color=SUGAR, fill="#FDE68A", width=1.0)
    for u, v, s in ((-1.05, -0.95, 0.5), (-0.45, -1.25, 0.55), (-0.75, -0.6, 0.42), (0.15, -1.3, 0.45)):
        c.polygon([(x + u + s * math.cos(t) * (1 + 0.16 * math.cos(5 * t)), y + v + 0.75 * s * math.sin(t) * (1 + 0.16 * math.cos(5 * t))) for t in np.linspace(0, 2 * math.pi, 50)], color=GREEN, fill="#BBF7D0", width=1.1)
    for u, v in ((-0.6, -1.0), (-0.2, -0.95)):
        c.circle((x + u, y + v), 0.16, color="#BE123C", fill="#FDA4AF", width=1.0)
    zooms = (("steak", (1.75, 6.6), (x - 1.2, y + 0.9)), ("chips", (W - 1.75, 6.6), (x + 1.35, y + 0.45)),
             ("salad", (1.75, 2.35), (x - 1.05, y - 0.95)), ("dressing", (W - 1.75, 2.35), (x + 0.15, y - 1.3)))
    text = {"steak": "protein and water", "chips": "starch and fat", "salad": "nearly all water", "dressing": "fat and a little water"}
    for name, (u, v), to in zooms:
        c.segment((u, v), to, color=GREY, width=0.8)
        c.circle((u, v), 1.2, color=INK, fill="white", width=1.2)
        words(c, u, v - 1.5, name)
        words(c, u, v - 1.93, text[name], color=GREY, size=FINE)
        if name == "steak":
            for k in range(3):
                coil(c, u + (0.15 if k % 2 else -0.1), v + 0.55 - 0.5 * k, 1.2, 4, 0.14)
            for a, b in ((-0.75, 0.2), (0.78, 0.35), (0.7, -0.35), (-0.6, -0.72), (0.2, -0.85)):
                drop(c, u + a, v + b, 0.1)
        elif name == "chips":
            for k in range(5):
                hexagon(c, u - 0.72 + 0.36 * k, v + 0.3 + (0.12 if k % 2 else 0), 0.2)
            for k in range(4):
                hexagon(c, u - 0.5 + 0.36 * k, v - 0.25 + (0.12 if k % 2 else 0), 0.2)
            zigzag(c, u, v - 0.72, 1.0, width=2.0)
        elif name == "salad":
            for a, b in ((-0.65, 0.35), (-0.15, 0.65), (0.4, 0.4), (0.0, 0.05), (0.7, -0.05), (-0.75, -0.25), (-0.3, -0.55), (0.3, -0.6)):
                drop(c, u + a, v + b, 0.15)
            hexagon(c, u + 0.55, v + 0.83, 0.13)
        else:
            for a, b in ((-0.2, 0.7), (0.15, 0.4), (-0.25, 0.05), (0.25, -0.75)):
                zigzag(c, u + a, v + b, 1.0, width=2.0)
            drop(c, u + 0.1, v - 0.45, 0.17)


@figure("e3-01-three-views", size=(FULL, 2.7), kind="three-views",
        alt="Three frames. What you see: a jar of clear syrup. What the particles do: small blue balls of water and larger ochre rings of sugar fill the liquid up to its surface, and three balls of water are in the air above. What the symbols say: the water activity is p over p zero, for this syrup 2.74 kPa over 3.17 kPa, which is 0.86.")
def views(c):
    page(c, FULL, 2.7)
    w = (W - 0.6) / 3
    for k, head in enumerate(("what you see", "what the particles do", "what the symbols say")):
        a = k * (w + 0.3)
        card(c, a, 0.2, a + w, 6.0)
        words(c, a + w / 2, 6.4, head)
    jar(c, w / 2, 1.0, 2.2, 3.2, 0.72, tint(SUGAR, 0.8))
    words(c, w / 2, 0.6, "sugar syrup", size=FINE, color=GREY)
    a = w + 0.3
    c.segment((a, 3.7), (a + w, 3.7), color=WATER, width=0.9)
    rings = [(0.7, 3.25), (2.2, 3.3), (3.4, 2.9), (1.45, 2.3), (2.9, 1.9), (0.65, 1.4), (2.1, 1.0), (3.6, 0.95)]
    for u, v in rings:
        sweet(c, a + u, v)
    rng = np.random.default_rng(4)
    done = []
    for u, v in rng.uniform((0.2, 0.42), (w - 0.2, 3.5), (900, 2)):
        if all(math.hypot(u - p, v - q) > 0.43 for p, q in rings) and all(math.hypot(u - p, v - q) > 0.29 for p, q in done) and len(done) < 60:
            done.append((u, v))
            disc(c, a + u, v)
    for u, v, s in ((0.8, 4.4, 1), (2.3, 5.2, -1), (3.4, 4.5, 1)):
        disc(c, a + u, v)
        c.arrow((a + u + 0.12 * s, v + 0.12), (a + u + 0.45 * s, v + 0.5), color=WATER, width=0.9)
    a = 2 * (w + 0.3) + w / 2
    c.text((a, 4.6), r"$a_\mathrm{w} = \dfrac{p}{p_0}$", size="large")
    c.text((a, 2.9), r"$= \dfrac{2.74\,\mathrm{kPa}}{3.17\,\mathrm{kPa}}$", size="large")
    c.text((a, 1.6), r"$= 0.86$", size="large")
    words(c, a, 0.6, "at 25 °C", size=FINE, color=GREY)


@figure("e3-01-honey-and-milk", size=(FULL, 2.9), kind="drawing",
        alt="Two squares, each made of a hundred small squares for 100 g of food. Honey has 17 blue squares for water and 82 ochre ones for sugar, and it keeps for years. Milk has 88 blue squares, 5 for sugar, 3 for fat, 3 for protein and 1 for the rest, and it keeps for days.")
def two(c):
    page(c, FULL, 2.9)
    s = 0.44
    for x, y0, name, parts, life in ((0.6, 1.3, "100 g of honey", (("water", 17), ("sugar", 82), ("rest", 1)), "keeps for years"),
                                 (W / 2 + 0.6, 1.3, "100 g of milk", (("water", 88), ("sugar", 5), ("fat", 3), ("protein", 3), ("rest", 1)), "keeps for days")):
        kinds = [n for n, k in parts for _ in range(k)]
        for i, n in enumerate(kinds):
            u, v = x + s * (i % 10), y0 + s * (i // 10)
            col = FOOD.get(n, GREY)
            c.polygon([(u, v), (u + s, v), (u + s, v + s), (u, v + s)], color="white", fill=FAT_LIGHT if n == "fat" else tint(col, 0.35 if n in ("water", "sugar") else 0.3), width=0.8)
        c.polygon([(x, y0), (x + 10 * s, y0), (x + 10 * s, y0 + 10 * s), (x, y0 + 10 * s)], color=INK, width=1.1)
        words(c, x + 5 * s, y0 + 10 * s + 0.4, name)
        words(c, x + 5 * s, y0 - 0.5, life, color=INK)
        lab, at = [("water", 17, WATER), ("sugar", 82, SUGAR)] if "honey" in name else [("water", 88, WATER), ("sugar", 5, SUGAR), ("fat", 3, FOOD["fat"]), ("protein", 3, PROTEIN)], x + 10 * s + 0.12
        rows = [y0 + 0.35, y0 + 2.4] if "honey" in name else [y0 + 1.9, y0 + 3.42, y0 + 3.88, y0 + 4.34]
        for (n, k, col), v in zip(lab, rows, strict=True):
            words(c, at, v, f"{n} {k}", pos="right", color=col, size=FINE)


@figure("e3-01-same-water", size=(FULL, 3.1), kind="drawing",
        alt="Two pairs of foods with bars for the percent of water and a dial for the water activity. Boiled ham has 70 percent of water and a water activity of 0.98. Soy sauce has 71 percent and 0.80. Salted butter has 16 percent and 0.94. Honey has 17 percent and 0.53 to 0.60.")
def same(c):
    page(c, FULL, 3.1)
    words(c, 6.1, 7.3, "water in 100 g", size=FINE, color=GREY)
    words(c, 11.1, 7.3, "water activity", size=FINE, color=GREY)
    rows = (("cooked ham", 70, (0.98,), 6.4), ("soy sauce", 71, (0.80,), 4.95), ("salted butter", 16, (0.94,), 2.9), ("honey", 17, (0.53, 0.60), 1.45))
    for name, water, act, y in rows:
        words(c, 0.1, y, name, pos="right")
        x0, full = 3.1, 5.0
        c.rounded_rect(x0, y - 0.32, x0 + full, y + 0.32, 0.08, color=GREY, width=0.8, fill="white", layer=FILL)
        c.polygon([(x0, y - 0.32), (x0 + full * water / 100, y - 0.32), (x0 + full * water / 100, y + 0.32), (x0, y + 0.32)], fill=tint(WATER, 0.45), color=WATER, width=0.8)
        words(c, x0 + full * water / 100 + (0.12 if water < 50 else -0.12), y, f"{water} g", pos="right" if water < 50 else "left", size=FINE)
        m, r = (11.1, y - 0.42), 0.85
        c.path([(m[0] + r * math.cos(t), m[1] + r * math.sin(t)) for t in np.linspace(0, math.pi, 40)], color=INK, width=1.0)
        c.segment((m[0] - r, m[1]), (m[0] + r, m[1]), color=INK, width=1.0)
        for k in range(6):
            t = math.pi * (1 - k / 5)
            c.segment((m[0] + 0.9 * r * math.cos(t), m[1] + 0.9 * r * math.sin(t)), (m[0] + r * math.cos(t), m[1] + r * math.sin(t)), color=INK, width=0.8)
        value = sum(act) / len(act)
        t = math.pi * (1 - value)
        c.segment(m, (m[0] + 0.78 * r * math.cos(t), m[1] + 0.78 * r * math.sin(t)), color=PROTEIN, width=1.8)
        words(c, 12.12, y - 0.1, f"{act[0]:.2f}" if len(act) == 1 else "0.53 to", pos="right", color=PROTEIN, size="" if len(act) == 1 else FINE)
        if len(act) == 2:
            words(c, 12.12, y - 0.5, "0.60", pos="right", color=PROTEIN, size=FINE)
    c.segment((0, 3.95), (W, 3.95), color=GREY, width=0.6)
    words(c, 0.1, 5.68, "nearly the same water", pos="right", color=GREY, size=FINE)
    words(c, 0.1, 2.18, "nearly the same water", pos="right", color=GREY, size=FINE)


@figure("e3-01-check-which", size=(FULL, 2.2), kind="particles",
        alt="Three dishes, A, B and C. A has twenty balls of water and two rings of sugar. B has twenty balls of water and ten rings of sugar. C has four balls of water and no sugar.")
def which(c):
    page(c, FULL, 2.2)
    w = (W - 0.8) / 3
    rng = np.random.default_rng(11)
    for k, (name, water, sugar) in enumerate((("A", 20, 2), ("B", 20, 10), ("C", 4, 0))):
        a = k * (w + 0.4)
        card(c, a, 0.75, a + w, 5.4)
        words(c, a + w / 2, 0.35, name)
        for u, v, r in place(rng, (0.15, 0.9, w - 0.15, 5.25), [0.27] * sugar + [0.14] * water, 0.1):
            (sweet if r > 0.2 else disc)(c, a + u, v, r)


@figure("e3-01-error-dry", size=(FULL, 2.3), kind="drawing",
        alt="Four foods that are called dry, each as a square of a hundred small squares for 100 g. Water fills 12 squares in raw rice, 12 in dry kidney beans, 16 in raisins and 2 in milk powder.")
def dry(c):
    page(c, FULL, 2.3)
    s = 0.27
    for k, (name, water) in enumerate((("raw rice", 11.6), ("dry kidney beans", 11.8), ("raisins", 15.5), ("milk powder", 2.5))):
        x, y = 0.35 + k * 3.35, 1.35
        for i in range(100):
            u, v = x + s * (i % 10), y + s * (i // 10)
            c.polygon([(u, v), (u + s, v), (u + s, v + s), (u, v + s)], color="white", fill=tint(WATER, 0.35) if i < round(water) else "#E5E7EB", width=0.6)
        c.polygon([(x, y), (x + 10 * s, y), (x + 10 * s, y + 10 * s), (x, y + 10 * s)], color=INK, width=1.0)
        words(c, x + 5 * s, y + 10 * s + 0.4, name)
        words(c, x + 5 * s, 0.9, f"{water} g of water", color=WATER, size=FINE)
    words(c, W / 2, 0.3, "in 100 g of the food, all of them called dry", color=GREY, size=FINE)
