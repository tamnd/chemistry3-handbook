"""I1, Chapter 14, Section 14.1. A grain of fertilizer, four cycles, three baths, residence times, and what people move."""

from _i1_14 import (BLUE, BROWN, FULL, GREEN, GREY, INK, MARK, RED, UNDER, VIOLET, ammonium, box, card, dihydrogenphosphate, dot, frame, label, lines, math, molecule, np, page, text, tint)

from chb.figlib import figure

HUE = {"N": BLUE, "S": BROWN, "Cl": GREEN, "P": VIOLET}


@figure("i1-14-three-views-fertilizer", size=(FULL, 2.6), kind="three-views",
        alt="Three pictures side by side. What you see: white grains, one of them large. What the particles do: ammonium ions and dihydrogenphosphate ions stand in turn in a solid. "
            "What the symbols say: a nitrogen with four hydrogens and one positive charge, and a phosphorus with four oxygens, two of them with a hydrogen, and one negative charge.")
def views(c):
    page(c, FULL, 2.6)
    for x, words in ((1.95, "what you see"), (6.3, "what the particles do"), (11.2, "what the symbols say")):
        text(c, x, 6.3, words)
    for x, y, r in ((1.95, 3.9, 1.15), (0.85, 1.75, 0.42), (1.95, 1.5, 0.36), (2.95, 1.85, 0.45), (3.3, 3.1, 0.3)):
        a = np.linspace(0, 2 * math.pi, 40, endpoint=False)
        c.path([(x + r * (1 + 0.05 * math.sin(3 * t + x) + 0.03 * math.cos(5 * t)) * math.cos(t), y + r * (0.92 + 0.05 * math.cos(2 * t + y)) * math.sin(t)) for t in a],
               closed=True, color="ink", fill="#F5F4EE", width=0.9)
        c.path([(x + 0.6 * r * math.cos(t), y + 0.6 * r * math.sin(t)) for t in np.linspace(1.9, 2.9, 12)], color="white", width=2.0)
    label(c, 1.95, 0.55, "white grains", "muted", "center")
    for i in range(4):
        for j in range(4):
            x, y = 4.75 + 1.04 * i, 1.75 + 1.05 * j
            plus = (i + j) % 2 == 0
            r = 0.36 if plus else 0.5
            c.circle((x, y), r, color=BLUE if plus else VIOLET, fill=tint(BLUE if plus else VIOLET, 0.75), width=0.9)
            text(c, x, y, "+" if plus else r"$-$", BLUE if plus else VIOLET)
    label(c, 6.3, 0.55, "ions in turn", "muted", "center")
    molecule(c, *ammonium(), turn=25, tilt=12, scale=0.85, at=(10.3, 4.55))
    molecule(c, *dihydrogenphosphate(), turn=20, tilt=14, scale=0.75, at=(10.3, 2.15))
    text(c, 11.75, 4.9, r"$\mathrm{NH_4^+}$", BLUE, "right")
    text(c, 11.75, 3.1, r"$\mathrm{H_2PO_4^-}$", VIOLET, "right")


# ------------------------------------------------------------------------------------------------ four ways round
@figure("i1-14-four-cycles", size=(FULL, 3.4), kind="drawing",
        alt="A plan with four places: air, living things, water and rock. Nitrogen goes between air and living things in both ways, and to the water. Sulfur goes from rock to the air and down with the rain into the water, and also from the rock straight into the water. "
            "Chlorine goes from rock to water and back. Phosphorus goes from rock to living things and to the water, and back to the rock. It has no gas, and only a little of it flies as dust.")
def cycles(c):
    page(c, FULL, 3.4)
    place = {"air": (3.0, 7.05, 10.4, 8.3, "#EEF5FD", "air"), "life": (0.3, 3.7, 4.1, 5.1, "#EDF7EE", "living things and soil"),
             "water": (9.2, 3.7, 13.1, 5.1, "#E3F0FA", "rivers and sea"), "rock": (3.0, 0.5, 10.4, 1.75, "#EFEAE2", "rock and mud")}
    for x0, y0, x1, y1, fill, name in place.values():
        card(c, x0, y0, x1, y1, "muted", fill, 0.2, 0.9)
        text(c, (x0 + x1) / 2, (y0 + y1) / 2, name)
    way = lambda p, q, s, w=2.2: c.arrow(p, q, color=HUE[s], width=w)
    way((3.5, 7.0), (1.55, 5.15), "N", 3.0)
    way((2.05, 5.15), (4.0, 7.0), "N", 3.0)
    way((4.15, 4.7), (9.15, 4.7), "N", 1.6)
    way((4.15, 4.1), (9.15, 4.1), "P", 1.6)
    way((3.6, 1.8), (1.7, 3.65), "P", 2.4)
    way((10.2, 3.65), (8.7, 1.8), "P", 2.0)
    way((5.4, 1.8), (6.2, 7.0), "S", 2.2)
    way((7.6, 7.0), (9.75, 5.15), "S", 2.2)
    way((11.1, 3.65), (9.5, 1.8), "S", 1.6)
    way((6.6, 1.8), (9.15, 3.85), "S", 1.4)
    way((7.6, 1.8), (9.5, 3.65), "Cl", 2.8)
    way((12.3, 3.65), (10.4, 1.4), "Cl", 1.2)
    for x, y, s in ((1.9, 6.3, "N"), (4.8, 5.0, "N"), (7.5, 3.8, "P"), (2.1, 2.5, "P"), (5.2, 3.2, "S"), (9.15, 6.25, "S"), (7.05, 2.75, "S"), (8.5, 2.12, "Cl"), (12.0, 2.5, "Cl")):
        text(c, x, y, rf"\textbf{{{s}}}", HUE[s])
    label(c, 0.2, 1.25, "P has no gas,", VIOLET)
    label(c, 0.2, 0.85, "only a little dust", VIOLET)


@figure("i1-14-phosphorus-one-way", size=(5.03, 2.75), kind="drawing",
        alt="A stair that goes down: rock on land, soil, river, bottom of the sea. Arrows marked with phosphorus go down from step to step. One dashed arrow goes up from the bottom of the sea to the rock, with the words millions of years.")
def one_way(c):
    page(c, 5.03, 2.75)
    steps = ((0.3, 5.3, "rock on land", "#D9CFC0"), (3.3, 4.1, "soil and plants", "#CFE3C8"), (6.3, 2.9, "river", "#CFE3F3"), (9.3, 1.5, "bottom of the sea", "#A9C6DF"))
    for k, (x, y, name, fill) in enumerate(steps):
        box(c, x, 0.3, x + 3.0, y, "muted", fill, 0.8)
        label(c, x + 1.5, y - 0.35, name, "ink", "center")
        if k < 3:
            y2 = steps[k + 1][1]
            c.arrow((x + 2.3, y + 0.12), (x + 3.7, y2 + 0.15), color=VIOLET, width=2.6)
    text(c, 1.3, 5.65, r"\textbf{P}", VIOLET)
    path = [((1 - u) ** 2 * 11.2 + 2 * u * (1 - u) * 7.0 + u * u * 1.95, (1 - u) ** 2 * 1.75 + 2 * u * (1 - u) * 7.7 + u * u * 5.38) for u in np.linspace(0, 1, 60)]
    c.path(path[:-4], color=RED, width=1.3, dash="dashed")
    c.arrow(path[-6], path[-1], color=RED, width=1.3)
    label(c, 8.2, 5.75, "lifted up as new land:", RED)
    label(c, 8.2, 5.3, "millions of years", RED)


# ------------------------------------------------------------------------------------------------ the baths
def bath(c, x, tap, drain, k=0.95):
    """A bath with its left edge at x. The outflow is drain times height, so the height ends at tap / drain."""
    w, base = 2.9, 2.0
    h = tap / drain
    box(c, x, base, x + w, base + k * h, None, "#BBD9F0", 0)
    c.path([(x, base + 3.0), (x, base), (x + w, base), (x + w, base + 3.0)], color="ink", width=1.8)
    c.segment((x, base + k * h), (x + w, base + k * h), color=BLUE, width=1.0)
    c.path([(x - 0.2, base + 3.55), (x + 0.7, base + 3.55), (x + 0.7, base + 3.3)], color="ink", width=2.4)                       # the tap
    c.segment((x + 0.7, base + 3.25), (x + 0.7, base + k * h), color=BLUE, width=2.0 * tap)
    d = 0.11 * drain
    box(c, x + w / 2 - d, base - 0.45, x + w / 2 + d, base + 0.02, None, "#BBD9F0", 0)
    for s in (-1, 1):
        c.segment((x + w / 2 + s * d, base - 0.45), (x + w / 2 + s * d, base), color="ink", width=1.2)
    c.arrow((x + w / 2, base - 0.4), (x + w / 2, base - 0.95), color=BLUE, width=1.0 + tap)
    return h


@figure("i1-14-bath-with-a-tap", size=(FULL, 2.95), kind="drawing",
        alt="Three baths. The first has a tap of 1 litre a minute and stands at 10 litres: 10 minutes. The second has a tap of 2 litres a minute and stands at 20 litres: 10 minutes. "
            "The third has a tap of 2 litres a minute and a drain twice as wide, and stands at 10 litres: 5 minutes.")
def baths(c):
    page(c, FULL, 2.95)
    for x, tap, drain, name in ((0.8, 1, 1, "first"), (5.3, 2, 1, "tap twice as fast"), (9.8, 2, 2, "and a wider drain")):
        h = bath(c, x, tap, drain)
        store, tau = round(10 * h), round(10 / drain)
        assert store / tap == tau
        text(c, x + 1.45, 7.05, r"\strut " + name)
        text(c, x + 1.9, 2.0 + 0.95 * h + 0.3, rf"{store}\,L", BLUE)
        label(c, x + 1.0, 5.45, rf"{tap}\,L a minute", BLUE)
        text(c, x + 1.45, 0.45, rf"$\tau = {tau}$ minutes", MARK)


# ------------------------------------------------------------------------------------------------ residence times
SEA, RIVER = 1.37e21, 3.25e16                                                                    # kg of sea water, kg of river water a year
STAY = ((SEA / RIVER, "water in the sea", BLUE), (SEA * 0.035 * 0.077 / (RIVER * 11.2e-6), "sulfate in the sea", BROWN), (SEA * 0.035 * 0.55 / (RIVER * 7.8e-6), "chloride in the sea", GREEN),
        (3.9e18 / 413e9, "nitrogen in the air", VIOLET))                                             # 7,600 kg of N2 over each m2 of 5.1e14 m2, 413 Mt fixed a year
assert [float(f"{t:.1e}") for t, _, _ in STAY] == [4.2e4, 1.0e7, 1.0e8, 9.4e6]


@figure("i1-14-stores-and-flows", size=(FULL, 2.3), kind="graph",
        alt="One line of time from ten thousand to one billion years, in steps of ten. Water in the sea 42,000 years, nitrogen in the air 9 million, sulfate in the sea 10 million, chloride in the sea 100 million years.")
def stores(c):
    page(c, FULL, 2.3)
    x = lambda t: 0.9 + 2.4 * (math.log10(t) - 4)
    c.arrow((0.4, 2.6), (13.35, 2.6), width=1.2)
    for k in range(4, 10):
        c.segment((x(10**k), 2.5), (x(10**k), 2.7), width=0.7)
        label(c, x(10**k), 2.15, {4: "10,000", 5: "100,000", 6: "1 million", 7: "10 million", 8: "100 million", 9: "1 billion"}[k], "ink", "center")
    for t, name, col in STAY:
        u = x(t) - (1.7 if name.startswith("nitrogen") else 0)
        dot(c, (x(t), 2.6), col, 0.13)
        c.segment((x(t), 2.6), (u, 3.7), color=col, width=0.9)
        a, b = name.split(" in ")
        lines(c, u, 4.35, a, "in " + b, pos="center", color=col)
    label(c, 13.3, 0.35, "years that an atom or a molecule stays, on average", "muted", "left")


# ------------------------------------------------------------------------------------------------ people and nature
@figure("i1-14-humans-in-the-cycle", size=(FULL, 3.0), kind="graph",
        alt="Four pairs of bars in million tonnes of the element a year. Nitrogen fixed: people 210, nature 203. Phosphorus: fertilizer 21, rivers in 1900 2. Sulfur: from people 58, from quiet volcanoes 12. "
            "Chloride: in dug salt 170, in rivers 254.")
def humans(c):
    page(c, FULL, 3.0)
    f = frame(c, (0, 4), (0, 270), (1.0, 1.75, 13.1, 6.6))
    for v in (0, 50, 100, 150, 200, 250):
        c.segment(tuple(f(0, v)), tuple(f(4, v)), color="muted", width=0.9 if v == 0 else 0.35, dash="solid" if v == 0 else "dotted", layer=UNDER)
        label(c, 0.85, f(0, v)[1], str(v), "ink", "left")
    pairs = (("N", 210, 203, "fixed by factories,", "crops, engines", "fixed by lightning", "and bacteria"), ("P", 21, 2, "fertilizer", "", "rivers,", "1900"),
             ("S", 58, 12, r"as SO$_2$,", "2005", "from quiet", "volcanoes"), ("Cl", 170, 254, "salt that", "is dug", "all rivers", ""))
    for i, (s, a, b, *w) in enumerate(pairs):
        for k, (v, col, words) in enumerate(((a, RED, w[:2]), (b, MARK, w[2:]))):
            x = f(i + 0.27 + 0.46 * k, 0)[0]
            y = f(0, v)[1]
            box(c, x - 0.42, 1.75, x + 0.42, y, col, tint(col, 0.55), 0.9)
            label(c, x, y + 0.22, str(v), col, "center")
            if s == "N":
                words = (("by people",) if k == 0 else ("by nature",))
            for j, u in enumerate(words):
                label(c, x, 1.42 - 0.38 * j, u, col, "center", size="scriptsize")
        text(c, f(i + 0.5, 0)[0], 0.42, rf"\textbf{{{s}}}", INK)
    label(c, 0.1, 7.2, "million tonnes a year", "muted")
    label(c, 9.0, 7.2, "people", RED)
    label(c, 10.6, 7.2, "nature", MARK)


INVENTED = (("bowl", 60, 20), ("pond", 900, 30), ("lake", 5000, 500))
assert [m / f for _, m, f in INVENTED] == [3, 30, 10]


@figure("i1-14-check-residence", size=(5.03, 2.3), kind="drawing",
        alt="Three stores with the flow out of each. Bowl: 60 kg, 20 kg a day. Pond: 900 kg, 30 kg a day. Lake: 5000 kg, 500 kg a day.")
def check(c):
    page(c, 5.03, 2.3)
    for (name, m, f), x, w, h in zip(INVENTED, (2.0, 5.7, 10.2), (0.9, 1.5, 2.15), (0.6, 0.95, 1.35), strict=True):
        t = np.linspace(math.pi, 2 * math.pi, 40)
        c.path([(x + w * math.cos(a), 3.9 + h * math.sin(a)) for a in t], closed=True, color="ink", fill="#BBD9F0", width=1.3)
        text(c, x, 5.2, rf"\textbf{{\strut {name}}}")
        label(c, x, 4.35, rf"{m}\,kg", BLUE, "center")
        c.arrow((x, 3.9 - h - 0.05), (x, 1.35), color=GREY, width=1.2 + math.log10(f))
        label(c, x, 0.85, rf"{f}\,kg a day", "ink", "center")
