"""E3, Chapter 1, Sections 2 and 3: the air above a food, water that leaves, Raoult and Norrish, the scale, and the limits of growth."""

from _e3_01 import *

W = 2.54 * FULL


def gauge(c, x, y, value, r=0.75, top=4.0):
    """A round pressure gauge with a hand; value in kPa from 0 to top."""
    c.circle((x, y), r, color=INK, fill="white", width=1.3)
    for k in range(5):
        t = math.radians(215 - 250 * k / 4)
        c.segment((x + 0.82 * r * math.cos(t), y + 0.82 * r * math.sin(t)), (x + r * math.cos(t), y + r * math.sin(t)), color=INK, width=0.8)
    t = math.radians(215 - 250 * value / top)
    c.segment((x, y), (x + 0.7 * r * math.cos(t), y + 0.7 * r * math.sin(t)), color=PROTEIN, width=1.7)
    c.point((x, y), color=INK, r=1.6)


@figure("e3-01-air-above", size=(FULL, 2.7), kind="apparatus",
        alt="Two closed boxes at 25 °C, each with a gauge on a tube. In the left box stands a dish of water, and the gauge shows 3.17 kPa. In the right box stands a dish of jam, there are fewer molecules of water in the air, and the gauge shows 2.74 kPa.")
def above(c):
    page(c, FULL, 2.7)
    rng = np.random.default_rng(6)
    for x, name, p, n, fill, col in ((0.3, "pure water", 3.17, 22, tint(WATER, 0.5), WATER), (7.0, "jam", 2.74, 19, "#FDA4AF", PROTEIN)):
        c.rounded_rect(x, 0.55, x + 4.0, 5.0, 0.12, color=INK, width=1.7, fill="white", layer=FILL)
        c.polygon([(x + 0.9, 1.0), (x + 3.1, 1.0), (x + 3.3, 1.65), (x + 0.7, 1.65)], color=INK, fill=fill, width=1.2)
        c.segment((x + 0.5, 0.9), (x + 3.5, 0.9), color=GREY, width=1.6)
        words(c, x + 2.0, 1.32, name, color=INK, size=FINE)
        for u, v, r in place(rng, (0.1, 1.85, 3.9, 4.9), [0.1] * n, 0.25):
            disc(c, x + u, v, r)
        c.path([(x + 4.0, 3.6), (x + 5.0, 3.6), (x + 5.0, 4.0)], color=INK, width=2.4)
        gauge(c, x + 5.0, 4.75, p)
        words(c, x + 5.15, 3.05, f"{p} kPa")
        words(c, x + 2.0, 0.15, "a closed box at 25 °C", size=FINE, color=GREY)
        words(c, x + 5.15, 2.5, "$p_0$" if p > 3 else "$p$", color=PROTEIN)


@figure("e3-01-fewer-leave", size=(FULL, 2.6), kind="particles",
        alt="Two surfaces of the same width. On the left there are ten molecules of water in the top layer, and five arrows show those that leave. On the right the top layer has two rings of sugar and six molecules of water, and three arrows leave.")
def fewer(c):
    page(c, FULL, 2.6)
    w = (W - 0.8) / 2
    for k, (name, rings) in enumerate((("pure water", ()), ("sugar syrup", ((1.3, 2.95), (4.42, 2.95), (3.0, 2.05), (0.8, 1.45), (5.2, 1.35), (2.2, 1.15))))):
        a = k * (w + 0.8)
        c.polygon([(a, 0.7), (a + w, 0.7), (a + w, 3.3), (a, 3.3)], fill=tint(WATER, 0.88), color=None, layer=BACK)
        c.segment((a, 3.3), (a + w, 3.3), color=WATER, width=1.0)
        c.path([(a, 4.2), (a, 0.7), (a + w, 0.7), (a + w, 4.2)], color=INK, width=1.6)
        for u, v in rings:
            sweet(c, a + u, v, 0.42)
        top = []
        for row in range(4):
            for m in range(10):
                u, v = 0.36 + 0.625 * m, 2.98 - 0.62 * row
                if all(math.hypot(u - p, v - q) > 0.59 for p, q in rings):
                    disc(c, a + u, v, 0.18)
                    if row == 0:
                        top.append(u)
        for i, u in enumerate(top):
            if i % 2 == 0:
                disc(c, a + u, 4.45 + 0.25 * (i % 4 == 0), 0.18)
                c.arrow((a + u, 3.42), (a + u, 4.15), color=WATER, width=1.1)
        words(c, a + w / 2, 0.3, name)
        words(c, a + w / 2, 5.9, f"{len(top)} balls of water at the surface, {len(range(0, len(top), 2))} leave", color=GREY, size=FINE)


@figure("e3-01-raoult-norrish", size=(FULL, 2.9), kind="graph",
        alt="A graph of the water activity against the mole fraction of water from 0.90 to 1. The straight line for an ideal mixture goes from 0.90 to 1. The curve for sucrose with the constant of Norrish lies below it and reaches 0.84 at 0.90. The jam with 65 percent of sucrose is at 0.911: 0.911 on the line and 0.863 on the curve.")
def raoult(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.3, W - 3.2, 6.5), (0.90, 1.0), (0.82, 1.0))
    p.axes((0.90, 0.92, 0.94, 0.96, 0.98, 1.0), (0.85, 0.90, 0.95, 1.0), "mole fraction of water", "water activity", fx="{:.2f}", fy="{:.2f}")
    p.curve(lambda x: x, color=GREY, dash="dashed")
    p.curve(lambda x: x * np.exp(-6.777 * (1 - x) ** 2), color=COMPUTED, width=1.8)
    x = syrup(65, 35)
    p.upright(x, None, x, color=SUGAR, width=0.9)
    p.dots((x, x), (x, norrish(x)), 2.0, SUGAR)
    p.text(x + 0.0015, 0.8375, "jam, 0.911", color=SUGAR, pos="right", size=FINE)
    p.text(x + 0.0025, norrish(x) - 0.002, "0.863", color=SUGAR, pos="right", size=FINE)
    p.text(x - 0.0015, x + 0.006, "0.911", color=SUGAR, pos="left", size=FINE)
    words(c, W - 3.0, p.at(1, 0.985)[1], "ideal mixture", color=GREY, pos="right", size=FINE)
    words(c, W - 3.0, p.at(1, 0.985)[1] - 0.42, "(Raoult)", color=GREY, pos="right", size=FINE)
    p.show("sucrose (Norrish)", (0.966, 0.905), 0.957, 0.957 * math.exp(-6.777 * 0.043 ** 2), pos="below", color=COMPUTED)


FOODS = (("tap water", 1.00), ("liver sausage", 0.96), ("cheese spread", 0.95), ("caviar", 0.92), ("jam, computed", 0.863), ("salami", 0.82), ("soy sauce", 0.80),
         ("water full of table salt", SALT), ("peanut butter", 0.70), ("heather honey", 0.60), ("thyme honey", 0.53))


@figure("e3-01-scale", size=(FULL, 3.5), kind="drawing",
        alt="A lying scale of water activity from 0.5 to 1. Above and below it foods hang on thin lines: thyme honey 0.53, heather honey 0.60, peanut butter 0.70, water full of table salt 0.75, soy sauce 0.80, salami 0.82, jam 0.86, caviar 0.92, cheese spread 0.95, liver sausage 0.96, tap water 1. A pale stripe below 0.65 has the words crisp, here or lower.")
def scale(c):
    page(c, FULL, 3.5)
    y = 4.3
    at = ruler(c, 0.6, W - 0.9, y)
    up = {"heather honey": 1, "water full of table salt": 2, "salami": 2, "caviar": 1, "liver sausage": 2, "tap water": 3, "jam, computed": 3}
    down = {"thyme honey": 1, "peanut butter": 1, "soy sauce": 2, "cheese spread": 1}
    for name, a in FOODS:
        s = 1 if name in up else -1
        n = up.get(name) or down[name]
        v = y + 0.45 + 0.62 * n if s > 0 else y - 0.62 - 0.72 * n
        side = "left" if a > 0.95 or a == SALT else "center"
        c.segment((at(a), y + (0.13 if s > 0 else -0.7)), (at(a), v - 0.24 * s), color=SUGAR if "jam" in name else WATER, width=0.9)
        words(c, at(a) + (0.3 if a > 0.955 else 0.12 if side == "left" else 0), v, f"{name} {a:.2f}", pos=side, size=FINE, color=SUGAR if "jam" in name else INK)
    c.polygon([(at(0.5), 0.75), (at(0.65), 0.75), (at(0.65), 1.35), (at(0.5), 1.35)], fill=tint(SUGAR, 0.85), color=None, layer=BACK)
    words(c, at(0.575), 1.05, "crisp: here or lower", size=FINE)
    c.arrow((at(0.98), 0.95), (at(0.72), 0.95), color=GREY, width=1.2)
    words(c, at(0.85), 0.55, "the water leaves less easily", size=FINE, color=GREY)


@figure("e3-01-check-scale", size=(FULL, 1.7), kind="drawing",
        alt="The scale of water activity from 0.5 to 1 with three arrows above it. A points to 0.96, B to 0.82 and C to 0.60.")
def check(c):
    page(c, FULL, 1.7)
    at = ruler(c, 0.6, W - 0.9, 1.6)
    for n, a in (("A", 0.96), ("B", 0.82), ("C", 0.60)):
        c.arrow((at(a), 2.75), (at(a), 1.8), color=PROTEIN, width=1.7)
        words(c, at(a), 3.1, n, color=PROTEIN)
    words(c, W / 2, 0.45, "water activity", size=FINE, color=GREY)


LIMITS = ((r"\textit{Campylobacter jejuni}", 0.987), (r"\textit{Clostridium botulinum}, type E", 0.97), (r"\textit{Escherichia coli}", 0.95), (r"\textit{Salmonella}", 0.94),
          (r"\textit{Clostridium botulinum}, type A", 0.935), (r"\textit{Listeria monocytogenes}", 0.92), (r"\textit{Staphylococcus aureus}", 0.83), ("most moulds", 0.80), (r"\textit{Aspergillus penicillioides}", 0.585))


@figure("e3-01-limits", size=(FULL, 3.4), kind="graph",
        alt="Nine lying bars that begin at the lowest water activity for growth and end at 1. Campylobacter jejuni 0.987, Clostridium botulinum type E 0.97, Escherichia coli 0.95, Salmonella 0.94, Clostridium botulinum type A 0.935, Listeria monocytogenes 0.92, Staphylococcus aureus 0.83, most moulds 0.80, Aspergillus penicillioides 0.585. A dashed line stands at the jam, 0.863, and only the last three bars reach over it.")
def limits(c):
    page(c, FULL, 3.4)
    p = Plot(c, (5.2, 1.25, W - 1.2, 8.0), (0.5, 1.0), (0, 9))
    p.axes((0.5, 0.6, 0.7, 0.8, 0.9, 1.0), (), "water activity", "", fx="{:.1f}", left=False)
    for k, (name, a) in enumerate(LIMITS):
        y = 8.5 - k
        x0, v = p.at(a, y)
        x1 = p.at(1, y)[0]
        col = "#4D7C0F" if "mould" in name or "Asper" in name else PROTEIN
        c.polygon([(x0, v - 0.22), (x1, v - 0.22), (x1, v + 0.22), (x0, v + 0.22)], color=col, fill=tint(col, 0.6), width=0.9)
        words(c, 5.0, v, name, pos="left", size=FINE)
        words(c, x0 - 0.1, v, f"{a:g}" if a != 0.80 else "0.80", pos="left", size=FINE, color=col)
    p.upright(0.863, 0, 9, color=SUGAR, width=1.3)
    c.text((p.at(0.863, 0)[0], 8.3), STRUT + "jam", color=SUGAR, size=FINE)


@figure("e3-01-cell", size=(FULL, 2.6), kind="particles",
        alt="Two cells. The left one lies in water, its inside fills the wall, and as many arrows go in as out. The right one lies in syrup with rings of sugar around it, its inside has drawn back from the wall, and arrows of water go out.")
def cells(c):
    page(c, FULL, 2.6)
    w = (W - 0.6) / 2
    rng = np.random.default_rng(9)
    inside = [(-0.55, 0.3), (-0.2, -0.45), (0.15, 0.4), (0.5, -0.2), (-0.05, 0.0), (0.6, 0.35), (-0.6, -0.25), (0.25, -0.55)]
    for k, (name, shrink, n) in enumerate((("in water, activity near 1", 0.04, 0), ("in syrup, activity 0.86", 0.38, 14))):
        a = k * (w + 0.6)
        c.rounded_rect(a, 0.7, a + w, 6.4, 0.14, color=GREY, width=0.9, fill=tint(WATER, 0.92), layer=BACK)
        x, y = a + w / 2, 3.55
        cell(c, x, y, 2.0, 1.45, shrink, spots=inside)
        free = lambda u, v: ((a + u - x) / 2.35) ** 2 + ((v - y) / 1.8) ** 2 > 1  # noqa: B023
        for u, v, r in place(rng, (0.05, 0.8, w - 0.05, 6.3), [0.24] * n + [0.09] * 34, 0.12, free):
            (sweet if r > 0.2 else disc)(c, a + u, v, r)
        for t in (25, 155, 270) if k == 0 else (25, 90, 155, 205, 335, 270):
            t = math.radians(t)
            r0, r1 = (0.78, 1.32) if k == 0 else (0.62, 1.3)
            p0, p1 = (x + 2.0 * r0 * math.cos(t), y + 1.45 * r0 * math.sin(t)), (x + 2.0 * r1 * math.cos(t), y + 1.45 * r1 * math.sin(t))
            c.arrow(p0, p1, color=WATER, width=1.6, both=k == 0)
        words(c, x, 0.3, name)


@figure("e3-01-gate", size=(FULL, 2.6), kind="drawing",
        alt="Three jars in a row. The first has milk powder with four sleeping cells. After a year the second jar has still four cells. When water comes and the jar stands warm, the third jar is full of cells.")
def gate(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(3)
    for k, (head, foot, n) in enumerate((("milk powder", "a few cells", 4), ("a long time later", "a few cells, still alive", 4), ("water in it, some hours warm", "a great many cells", 46))):
        x = 2.0 + 4.72 * k
        jar(c, x, 1.2, 2.5, 3.5, 0.8, "#F3F4F6" if k < 2 else tint(WATER, 0.75), lid=k < 2)
        for u, v, _ in place(rng, (-1.05, 1.5, 1.05, 3.75), [0.1] * n, 0.5 if n < 9 else 0.05):
            t = rng.uniform(0, math.pi)
            c.segment((x + u - 0.08 * math.cos(t), v - 0.08 * math.sin(t)), (x + u + 0.08 * math.cos(t), v + 0.08 * math.sin(t)), color="#4D7C0F", width=3.6)
        words(c, x, 5.7, head, size=FINE)
        words(c, x, 0.6, foot, size=FINE, color="#4D7C0F")
        if k < 2:
            c.arrow((x + 1.65, 2.9), (x + 3.05, 2.9), color=INK, width=1.5)
            if k == 1:
                drop(c, x + 2.3, 3.4, 0.24)
