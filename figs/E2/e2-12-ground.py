"""E2, Chapter 12: the pictures of the ground. The yard cut open, the landfills, the grains, the sand in the pot, the iron, the roots and the lab."""

from _e2_12 import (
    AIR,
    BACK,
    BLUE,
    CLAY,
    COMPUTED,
    FINE,
    FULL,
    GREY,
    INK,
    IRON,
    LIFE,
    SAND,
    SKY,
    STUFF,
    WATER,
    WET,
    arrow,
    dots,
    drop,
    figure,
    formula,
    grains,
    hill,
    house,
    math,
    np,
    page,
    plume,
    room,
    spread,
    sun,
    tint,
    tree,
    views,
    well,
    words,
)


def yard(c, top, water, floor, low, x1=13.2):
    """The ground cut open: dry sand, sand full of water, and clay."""
    room(c, 0.2, water, x1, top, tint(SAND, 0.25), None)
    room(c, 0.2, floor, x1, water, tint(BLUE, 0.55), None)
    room(c, 0.2, low, x1, floor, tint(CLAY, 0.35), None)
    c.segment((0.2, top), (x1, top), color=LIFE, width=2.0)
    c.segment((0.2, water), (x1, water), color=WATER, width=1.2)


@figure("e2-12-opening-behind-the-cleaner", size=(FULL, 3.0), kind="story",
        alt="A shop on a yard and the ground below it cut open. A pipe behind the shop drips red into the sand. The red goes down through dry sand into sand full of water, spreads on clay, and a red tongue goes to the right with the water. At the right end of the picture a house has a well, and a large question mark stands between the tongue and the well.")
def opening(c):
    page(c, FULL, 3.0)
    yard(c, 4.9, 3.2, 1.0, 0.3)
    c.polygon([(0.7, 4.9), (3.1, 4.9), (3.1, 6.6), (0.7, 6.6)], fill="#F1F5F9", color=INK, width=1.1)
    c.polygon([(0.55, 6.6), (3.25, 6.6), (3.05, 7.0), (0.75, 7.0)], fill="#94A3B8", color=INK, width=1.0)
    words(c, 1.9, 6.15, r"\textbf{dry cleaner}", size=FINE)
    c.polygon([(1.0, 4.9), (1.5, 4.9), (1.5, 5.75), (1.0, 5.75)], fill="white", color=INK, width=0.8)
    c.polygon([(1.9, 5.15), (2.8, 5.15), (2.8, 5.8), (1.9, 5.8)], fill=SKY, color=INK, width=0.8)
    c.path([(3.1, 5.3), (3.7, 5.3), (3.7, 5.12)], color="#64748B", width=3.6)
    plume(c, 3.75, 2.0, 5.2, 1.5, k=0.6)
    c.polygon([(3.62, 4.9), (3.82, 4.9), (4.1, 3.2), (4.25, 1.25), (4.7, 1.0), (3.1, 1.0), (3.4, 1.25), (3.45, 3.2)], fill=tint(STUFF, 0.3), color=STUFF, width=0.8)
    c.point((3.7, 5.0), color=STUFF, r=2.6)
    words(c, 4.35, 5.3, "1970", STUFF, pos="right")
    house(c, 12.2, 4.9, 1.2, 0.85)
    well(c, 11.1, 4.9, 3.1)
    words(c, 9.7, 2.1, r"\Huge\textbf{?}", STUFF)
    words(c, 7.0, 4.1, "sand with air in it", size=FINE)
    arrow(c, (5.6, 2.95), (7.4, 2.95), WATER, 1.4)
    words(c, 7.55, 2.95, "ground water", WATER, pos="right", size=FINE)
    words(c, 7.0, 0.65, "clay", size=FINE)


@figure("e2-12-look-here-first", size=(FULL, 2.3), kind="drawing",
        alt="The ground cut open. At the left a dark red patch, named source. From it a pale red tongue goes to the right, named plume. At the right a pipe goes down to the water, named well, and a person's house stands beside it. Three numbers mark the three places.")
def look(c):
    page(c, FULL, 2.3)
    yard(c, 3.6, 2.9, 0.75, 0.3)
    plume(c, 2.6, 1.7, 8.2, 1.25)
    c.polygon([(1.7, 0.75), (3.3, 0.75), (3.0, 1.35), (2.75, 2.6), (2.35, 2.6), (2.1, 1.35)], fill=tint(STUFF, 0.15), color=STUFF, width=0.9)
    well(c, 11.4, 3.6, 2.2)
    house(c, 12.5, 3.6, 0.95, 0.6)
    for x, n, t, ink in ((2.5, 1, "source", STUFF), (6.8, 2, "plume", STUFF), (11.4, 3, "well", INK)):
        words(c, x, 5.05, rf"\textbf{{{n}\quad {t}}}", ink)
        c.segment((x, 4.8), (x, {1: 2.7, 2: 2.35, 3: 4.0}[n]), color=GREY, width=0.8)


@figure("e2-12-landfill-cut-open", size=(FULL, 3.1), kind="drawing",
        alt="A hill of waste cut open. Below lie clay, a black sheet and gravel with pipes. The waste lies in three layers with thin layers of soil between them. A green cover lies on it. Two wells take gas up to a flame. A pipe below takes the leachate to a tank at the side.")
def landfill(c):
    page(c, FULL, 3.1)
    x0, x1 = 1.2, 10.6
    room(c, 0.2, 0.3, 13.2, 0.95, tint(BLUE, 0.4), None)
    room(c, 0.2, 0.95, 13.2, 2.2, tint(SAND, 0.2), None)
    room(c, x0 - 0.3, 0.95, x1 + 0.3, 1.5, CLAY, None)
    c.segment((x0 - 0.3, 1.55), (x1 + 0.3, 1.55), color="#111827", width=3.0)
    room(c, x0, 1.62, x1, 2.05, "#E5E7EB", None)
    for x in np.linspace(x0 + 0.6, x1 - 0.6, 9):
        c.circle((x, 1.82), 0.1, color=INK, fill="white", width=0.8)
    f = hill(c, x0, x1, 2.05, 4.3)
    for y in (3.4, 4.75):
        xs = [x for x in np.linspace(x0, x1, 200) if f(x) > y + 0.05]
        c.segment((min(xs), y), (max(xs), y), color="#8B6B3F", width=2.6)
    for x in (4.3, 7.4):
        c.segment((x, 2.6), (x, 6.75), color="white", width=5.0)
        c.segment((x, 2.6), (x, 6.75), color=INK, width=1.0, dash="dashed")
    c.path([(4.3, 6.7), (4.3, 6.95), (9.2, 6.95), (9.2, 7.05)], color="#64748B", width=2.4)
    c.segment((7.4, 6.7), (7.4, 6.95), color="#64748B", width=2.4)
    c.polygon([(9.05, 7.05), (9.35, 7.05), (9.45, 7.3), (9.2, 7.7), (8.95, 7.3)], fill="#F59E0B", color="#C2410C", width=0.9)
    c.path([(x1 - 0.6, 1.82), (11.4, 1.82), (11.4, 2.5)], color="#64748B", width=2.2)
    c.polygon([(11.0, 2.5), (12.3, 2.5), (12.3, 3.5), (11.0, 3.5)], fill="#CBD5E1", color=INK, width=1.0)
    c.polygon([(11.05, 2.55), (12.25, 2.55), (12.25, 3.0), (11.05, 3.0)], fill="#A16207", color=None)
    words(c, 12.2, 3.85, "leachate", size=FINE)
    words(c, 9.65, 7.35, "gas to the flame", size=FINE, pos="right")
    for y, v, t in ((6.1, 6.0, "cover"), (5.3, 4.75, "soil"), (4.55, 4.2, "waste")):
        xs = [x for x in np.linspace(x0, x1, 200) if f(x) >= v]
        x = max(xs) - (0.15 if t != "cover" else 0.0)
        c.segment((11.0, y), (x, v if t != "cover" else f(x)), color=GREY, width=0.7)
        words(c, 11.1, y, t, size=FINE, pos="right")
    words(c, 0.1, 3.95, "gravel", size=FINE, pos="right")
    words(c, 0.1, 3.5, "pipes", size=FINE, pos="right")
    c.segment((0.6, 3.25), (1.6, 1.9), color=GREY, width=0.7)
    words(c, 11.55, 1.45, "plastic sheet", size=FINE, pos="right")
    c.segment((11.5, 1.45), (10.95, 1.55), color=GREY, width=0.7)
    words(c, 5.9, 1.2, "clay", "white", size=FINE)
    words(c, 5.9, 0.62, "ground water, far below", size=FINE)


@figure("e2-12-check-guard", size=(FULL, 2.3), kind="drawing",
        alt="Three small hills of waste. A: a red-brown arrow goes down through a gap in the floor. B: arrows go up through the cover, and no pipe stands in the hill. C: the hill has no cover, and pieces fly over the fence to the right.")
def guard(c):
    page(c, FULL, 2.3)
    for k, name in enumerate("ABC"):
        x0 = 0.3 + 4.45 * k
        x1 = x0 + 3.6
        room(c, x0 - 0.1, 0.3, x1 + 0.4, 1.3, tint(SAND, 0.2), None)
        room(c, x0, 1.3, x1, 1.55, CLAY, None)
        c.segment((x0, 1.6), (x1, 1.6), color="#111827", width=2.6)
        f = hill(c, x0, x1, 1.68, 1.9, cover=name != "C", seed=4 + k, bags=11)
        m = (x0 + x1) / 2
        words(c, x0 + 0.1, 5.15, rf"\large\textbf{{{name}}}")
        if name != "B":
            c.segment((m - 0.3, 2.0), (m - 0.3, 4.1), color="#64748B", width=2.6)
            c.polygon([(m - 0.42, 4.1), (m - 0.18, 4.1), (m - 0.12, 4.3), (m - 0.3, 4.6), (m - 0.48, 4.3)], fill="#F59E0B", color="#C2410C", width=0.8)
        if name == "A":
            c.polygon([(m + 0.25, 1.25), (m + 0.75, 1.25), (m + 0.75, 1.7), (m + 0.25, 1.7)], fill="#D6CDBF", color=None)
            arrow(c, (m + 0.5, 1.75), (m + 0.5, 0.45), "#92400E", 2.6)
        if name == "B":
            for x in (m - 0.9, m, m + 0.9):
                arrow(c, (x, f(x) - 0.1), (x + 0.1, f(x) + 1.05), GREY, 1.8)
        if name == "C":
            c.segment((x1 + 0.15, 1.3), (x1 + 0.15, 2.3), color=INK, width=1.4)
            for x, y in ((m + 1.0, 3.6), (m + 1.6, 3.95), (m + 2.1, 3.2), (m + 0.5, 4.2)):
                c.polygon([(x - 0.13, y - 0.09), (x + 0.11, y - 0.12), (x + 0.15, y + 0.1), (x - 0.09, y + 0.12)], fill="white", color=INK, width=0.7)
            arrow(c, (m + 0.2, 4.7), (m + 1.7, 4.7), AIR, 1.6)
            words(c, m + 0.95, 5.05, "wind", AIR, size=FINE)


@figure("e2-12-water-between-grains", size=(FULL, 2.6), kind="drawing",
        alt="Left, round grains with blue water in all the gaps between them, and three arrows that wind their way around the grains. Right, struck through, a tunnel under the ground with a river in it.")
def between(c):
    page(c, FULL, 2.6)
    g = grains(c, 0.3, 0.5, 7.5, 5.7, r=0.55, seed=6)
    for y0 in (1.5, 3.1, 4.25):
        pts, y = [], y0
        for x in np.linspace(0.4, 7.4, 150):
            push = 0.0
            for a, b, s in g:
                d = math.hypot(x - a, y - b)
                if d < s + 0.45:
                    push += (1 if y >= b else -1) * (s + 0.45 - d) * 0.35
            y = min(5.6, max(0.6, y + push))
            pts.append((x, y))
        q = np.array(pts)
        q[:, 1] = np.convolve(np.pad(q[:, 1], 3, mode="edge"), np.ones(7) / 7, mode="valid")
        c.path([tuple(v) for v in q[:-6]], color=WATER, width=1.7)
        arrow(c, tuple(q[-9]), tuple(q[-1]), WATER, 1.7)
    words(c, 3.9, 6.1, r"\textbf{what it is}")
    words(c, 10.9, 6.1, r"\textbf{what it is not}")
    room(c, 8.4, 0.5, 13.2, 5.0, tint(SAND, 0.2), None)
    c.segment((8.4, 5.0), (13.2, 5.0), color=LIFE, width=2.0)
    t = np.linspace(0, 1, 60)
    up = [(8.4 + 4.8 * a, 3.5 + 0.25 * math.sin(7 * a)) for a in t]
    low = [(8.4 + 4.8 * a, 1.5 + 0.2 * math.sin(6 * a + 1)) for a in t[::-1]]
    c.polygon(up + low, fill="#4B5563", color=INK, width=1.0)
    mid = [(8.4 + 4.8 * a, 2.35 + 0.09 * math.sin(30 * a)) for a in t]
    c.polygon(mid + low, fill=BLUE, color=WATER, width=1.0)
    c.segment((8.5, 0.6), (13.1, 4.9), color=STUFF, width=2.6)


@figure("e2-12-stop-and-go", size=(FULL, 2.6), kind="particles",
        alt="Grains in water. Ten red molecules: six are in the water between the grains, each with a small arrow, and four sit on the skin of a grain. Four blue ions of a salt are all in the water.")
def stop(c):
    page(c, FULL, 2.6)
    room(c, 0.3, 1.1, 13.1, 6.2, WET, None)
    g = [(2.2, 2.6, 1.0), (4.7, 4.9, 1.05), (6.9, 2.3, 1.0), (9.3, 4.6, 1.1), (11.5, 2.4, 1.0), (1.4, 5.3, 0.7), (12.2, 5.35, 0.7)]
    for x, y, s in g:
        c.circle((x, y), s + 0.1, color=None, fill="#8B5E34")
        c.circle((x, y), s, color="#92703A", fill=tint(SAND, 0.1), width=0.8)
    held = [(0, 55), (1, 250), (3, 200), (4, 120)]
    swim = [(2.75, 4.25), (5.4, 3.5), (2.45, 5.6), (6.6, 5.0), (8.9, 2.4), (10.9, 4.2)]
    for k, a in held:
        x, y, s = g[k]
        c.circle((x + (s + 0.17) * math.cos(math.radians(a)), y + (s + 0.17) * math.sin(math.radians(a))), 0.17, color=INK, fill=STUFF, width=0.8)
    for x, y in swim:
        c.circle((x, y), 0.17, color=INK, fill=STUFF, width=0.8)
        arrow(c, (x + 0.22, y), (x + 0.85, y), STUFF, 1.3)
    for x, y in ((4.3, 2.4), (7.1, 5.8), (9.7, 1.7), (6.6, 4.2)):
        c.circle((x, y), 0.13, color=INK, fill=WATER, width=0.8)
        arrow(c, (x + 0.18, y), (x + 0.8, y), WATER, 1.3)
    assert len(held) + len(swim) == 10
    c.circle((0.7, 0.55), 0.17, color=INK, fill=STUFF, width=0.8)
    words(c, 1.05, 0.55, "solvent, 10 molecules: 6 go and 4 stand", pos="right", size=FINE)
    c.circle((8.3, 0.55), 0.13, color=INK, fill=WATER, width=0.8)
    words(c, 8.6, 0.55, "salt: always on the way", pos="right", size=FINE)


@figure("e2-12-two-rinses", size=(FULL, 2.5), kind="drawing",
        alt="Three equal pots of sand. In the first, all of the salt: 27 red dots. After one rinse 9 dots are left, one third. After two rinses 3 dots, one ninth. Between the pots, arrows with two litres of clean water in and two litres of salty water out.")
def rinses(c):
    page(c, FULL, 2.5)
    for k, (n, t) in enumerate(((27, "all of it"), (9, "one third"), (3, "one ninth"))):
        x0 = 0.4 + 4.75 * k
        x1 = x0 + 3.1
        c.polygon([(x0, 5.0), (x0 + 0.3, 1.3), (x1 - 0.3, 1.3), (x1, 5.0)], fill=WET, color=None, layer=BACK)
        for p in spread(60, x0 + 0.5, 1.5, x1 - 0.5, 4.5, seed=7, far=0.28):
            c.circle(tuple(p), 0.12, color="#92703A", fill=tint(SAND, 0.2), width=0.5)
        dots(c, spread(27, x0 + 0.5, 1.55, x1 - 0.5, 4.4, seed=11, far=0.36)[:n], r=3.0)
        c.path([(x0, 5.0), (x0 + 0.3, 1.3), (x1 - 0.3, 1.3), (x1, 5.0)], color=INK, width=1.4)
        words(c, (x0 + x1) / 2, 0.75, rf"\textbf{{{t}}}", STUFF)
        if k < 2:
            words(c, x1 + 0.82, 5.75, "2 L clean in", WATER, size=FINE)
            arrow(c, (x1 + 0.3, 3.2), (x1 + 1.4, 3.2), INK, 1.8)
            words(c, x1 + 0.82, 0.25, "2 L salty out", STUFF, size=FINE)


@figure("e2-12-three-views-iron-wall", size=(FULL, 2.7), kind="three-views",
        alt="Three views. What you see: a trench filled with dark grains across the way of the ground water, which comes red from the left and goes on blue. The particles: a molecule of tetrachloroethene at the surface of an iron grain, a chloride ion that leaves, and two electrons. The symbols: iron gives two electrons and becomes the ion with two charges; C2Cl4 takes them, and chloride leaves.")
def iron_views(c):
    page(c, FULL, 2.7)
    a, b, s = views(c)
    room(c, a - 1.95, 0.45, a + 1.95, 4.1, tint(BLUE, 0.55), None)
    c.segment((a - 1.95, 4.1), (a + 1.95, 4.1), color=LIFE, width=2.0)
    room(c, a - 1.95, 1.2, a - 0.35, 3.0, tint(STUFF, 0.55), None)
    room(c, a - 0.35, 0.6, a + 0.35, 4.1, "#94A3B8", INK)
    for p in spread(60, a - 0.28, 0.7, a + 0.28, 4.0, seed=3, far=0.13):
        c.circle(tuple(p), 0.06, color=None, fill="#334155")
    arrow(c, (a - 1.8, 2.1), (a - 0.55, 2.1), STUFF, 1.8)
    arrow(c, (a + 0.55, 2.1), (a + 1.8, 2.1), WATER, 1.8)
    words(c, a, 4.75, "a trench full of iron", size=FINE)
    t = np.linspace(0, math.pi, 60)
    c.polygon([(b + 1.75 * math.cos(v), 0.42 + 1.25 * math.sin(v)) for v in t], fill="#94A3B8", color=IRON, width=1.2)
    words(c, b, 1.0, "iron grain", size=FINE)
    formula(c, "tetrachloroethene", b - 0.35, 3.45, 0.62)
    for dx in (-1.05, -0.75):
        arrow(c, (b + dx, 1.6), (b + dx, 2.45), COMPUTED, 1.4)
    words(c, b - 0.5, 2.0, "2 e$^-$", COMPUTED, size=FINE, pos="right")
    c.circle((b + 1.4, 4.3), 0.3, color="#15803D", fill=tint("#22C55E", 0.5), width=1.0)
    words(c, b + 1.4, 4.3, "Cl$^-$", size=FINE)
    arrow(c, (b + 0.72, 3.95), (b + 1.06, 4.15), GREY, 1.1)
    words(c, s, 4.4, r"$\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$")
    words(c, s, 3.0, r"$\mathrm{C_2Cl_4 + H^+ + 2\,e^-}$")
    words(c, s, 2.4, r"$\mathrm{\rightarrow C_2HCl_3 + Cl^-}$")
    words(c, s, 1.2, "the first of four steps", size=FINE)


@figure("e2-12-iron-gives-electrons", size=(FULL, 2.5), kind="mechanism",
        alt="Left, four iron atoms, each with two electrons, eight in all. An arrow carries eight electrons to a molecule of tetrachloroethene. On the right are ethene and four chloride ions.")
def ledger(c):
    page(c, FULL, 2.5)
    words(c, 1.9, 5.9, r"\textbf{gives}", IRON)
    words(c, 7.0, 5.9, r"\textbf{takes}", STUFF)
    words(c, 11.7, 5.9, r"\textbf{what is left}")
    for k in range(4):
        y = 4.85 - 1.0 * k
        c.circle((1.2, y), 0.36, color=IRON, fill="#CBD5E1", width=1.2)
        words(c, 1.2, y, "Fe", size=FINE)
        for d in (0.0, 0.32):
            c.point((2.0 + d, y), color=COMPUTED, r=3.0)
    words(c, 1.9, 0.75, r"$\mathrm{4\,Fe \rightarrow 4\,Fe^{2+} + 8\,e^-}$", size=FINE)
    arrow(c, (2.9, 3.35), (5.2, 3.35), COMPUTED, 2.2)
    words(c, 4.05, 3.75, "8 electrons", COMPUTED, size=FINE)
    formula(c, "tetrachloroethene", 7.0, 3.35, 0.85)
    words(c, 7.0, 1.3, r"with 4 $\mathrm{H^+}$ from the water", size=FINE)
    arrow(c, (8.8, 3.35), (10.0, 3.35), INK, 1.8)
    words(c, 11.7, 4.75, r"$\mathrm{H_2C{=}CH_2}$")
    words(c, 11.7, 4.25, "ethene", size=FINE)
    for k in range(4):
        x, y = 11.1 + 1.2 * (k % 2), 3.0 - 1.0 * (k // 2)
        c.circle((x, y), 0.36, color="#15803D", fill=tint("#22C55E", 0.5), width=1.0)
        words(c, x, y, "Cl$^-$", size=FINE)
    words(c, 11.7, 1.3, "chloride", size=FINE)


@figure("e2-12-plants-and-microbes", size=(FULL, 2.9), kind="drawing",
        alt="Left, two poplars whose roots reach into the ground water. Arrows show water going up into the roots, and the red plume ends under the trees. Right, a chain of five substances from tetrachloroethene to ethene, with four, three, two, one and no chlorine atoms, and a microbe beside each arrow.")
def helpers(c):
    page(c, FULL, 2.9)
    x1 = 6.1
    room(c, 0.2, 1.9, x1, 3.3, tint(SAND, 0.25), None)
    room(c, 0.2, 0.4, x1, 1.9, tint(BLUE, 0.55), None)
    c.segment((0.2, 3.3), (x1, 3.3), color=LIFE, width=2.0)
    plume(c, 0.25, 1.15, 4.6, 0.9)
    for x in (3.3, 5.0):
        tree(c, x, 3.3, 1.35)
        for dx, d in ((-0.75, 1.55), (-0.3, 2.0), (0.25, 1.9), (0.7, 1.5)):
            c.path([(x, 3.3), (x + 0.45 * dx, 2.7), (x + dx, 3.3 - d)], color="#78350F", width=1.3)
        arrow(c, (x + 0.05, 1.35), (x + 0.05, 2.5), WATER, 1.6)
    sun(c, 1.1, 6.2, 0.36)
    words(c, 1.35, 2.6, "roots drink", size=FINE)
    steps = [("tetrachloroethene", 4), ("trichloroethene", 3), (r"\textit{cis}-1,2-dichloroethene", 2), ("vinyl chloride", 1), ("ethene", 0)]
    for k, (n, m) in enumerate(steps):
        y = 6.6 - 1.42 * k
        words(c, 7.3, y, n, pos="right", size=FINE)
        for j in range(4):
            c.circle((11.6 + 0.42 * j, y), 0.15, color="#15803D" if j < m else tint(GREY, 0.5), fill=tint("#22C55E", 0.4) if j < m else "white", width=0.9)
        if k < 4:
            arrow(c, (7.9, y - 0.35), (7.9, y - 1.05), INK, 1.4)
            c.rounded_rect(8.2, y - 0.88, 8.95, y - 0.54, 0.16, color=LIFE, width=1.0, fill=tint(LIFE, 0.6))
            c.segment((8.95, y - 0.71), (9.4, y - 0.6), color=LIFE, width=0.9)
    words(c, 13.2, 7.1, "chlorine atoms", size=FINE, pos="left")


def cup(c, x, y, w, h, level, ink):
    c.polygon([(x - w / 2 + 0.1, y), (x + w / 2 - 0.1, y), (x + w / 2 - 0.1 + 0.1 * level, y + h * level), (x - w / 2 + 0.1 - 0.1 * level, y + h * level)], fill=ink, color=None)
    c.path([(x - w / 2, y + h), (x - w / 2 + 0.1, y), (x + w / 2 - 0.1, y), (x + w / 2, y + h)], color=INK, width=1.2)


@figure("e2-12-lab-salty-sand", size=(FULL, 3.3), kind="drawing",
        alt="Four cups with a filter of sand in each. From the left: salty, salty and rinsed, clean, clean and rinsed. Red dots of salt are in the first filter only. Three drops above the second and the fourth stand for three rinses. Below, four saucers after a week: a few short seedlings on the first, and many tall ones on the other three.")
def lab(c):
    page(c, FULL, 3.3)
    rng = np.random.default_rng(8)
    for k, (n, salty, rinsed) in enumerate((("salty", 1, 0), ("salty, rinsed", 1, 1), ("clean", 0, 0), ("clean, rinsed", 0, 1))):
        x = 1.75 + 3.3 * k
        words(c, x, 8.0, rf"\textbf{{{n}}}", size=FINE)
        if rinsed:
            for j in range(3):
                drop(c, x - 0.6 + 0.6 * j, 7.0, 0.16)
        else:
            words(c, x, 7.0, "no rinse", GREY, size=FINE)
        cup(c, x, 4.0, 1.9, 2.3, 0.28, WET)
        c.polygon([(x - 0.98, 6.45), (x + 0.98, 6.45), (x + 0.38, 4.95), (x - 0.38, 4.95)], fill="#F8F5EC", color="#8B7E6A", width=1.0)
        c.polygon([(x - 0.68, 5.75), (x + 0.68, 5.75), (x + 0.36, 5.0), (x - 0.36, 5.0)], fill=SAND, color="#92703A", width=0.8)
        if salty and not rinsed:
            dots(c, spread(9, x - 0.42, 5.1, x + 0.42, 5.65, seed=5, far=0.2), r=2.4)
        arrow(c, (x, 3.75), (x, 3.0), GREY, 1.2)
        c.polygon([(x - 1.3, 1.05), (x + 1.3, 1.05), (x + 0.9, 0.7), (x - 0.9, 0.7)], fill="white", color=INK, width=1.1)
        c.polygon([(x - 0.95, 1.05), (x + 0.95, 1.05), (x + 0.8, 1.25), (x - 0.8, 1.25)], fill=SAND, color="#92703A", width=0.8)
        for u in np.linspace(x - 0.72, x + 0.72, 9):
            grown = not (salty and not rinsed)
            if not grown and rng.random() > 0.45:
                continue
            h = (0.85 + 0.35 * rng.random()) * (1.0 if grown else 0.35)
            c.segment((u, 1.25), (u + 0.04, 1.25 + h), color=LIFE, width=1.2)
            for s in (-1, 1):
                c.circle((u + 0.04 + s * 0.07, 1.27 + h), 0.065, color=None, fill=LIFE)
    words(c, 6.73, 0.25, "after a week, as we expect it", size=FINE)


@figure("e2-12-error-digging-ends-it", size=(FULL, 3.0), kind="drawing",
        alt="Two pictures. Above, before: a dark red patch in the ground and a red plume that goes from it to the right. Below, after: a hole where the patch was, a lorry's load as a red hill in another town at the right, and the plume in the same place as before.")
def digging(c):
    page(c, FULL, 3.0)
    for y, name in ((4.6, "before"), (0.7, "after")):
        room(c, 1.5, y, 9.2, y + 1.7, tint(BLUE, 0.6), None)
        room(c, 1.5, y + 1.2, 9.2, y + 1.7, tint(SAND, 0.25), None)
        c.segment((1.5, y + 1.7), (9.2, y + 1.7), color=LIFE, width=2.0)
        words(c, 0.1, y + 1.0, rf"\textbf{{{name}}}", pos="right")
        plume(c, 3.3, y + 0.6, 5.2, 0.75)
        house(c, 8.3, y + 1.7, 0.6, 0.45, chimney=False)
    c.polygon([(2.1, 6.3), (3.8, 6.3), (3.5, 4.9), (2.4, 4.9)], fill=tint(STUFF, 0.25), color=STUFF, width=1.0)
    c.polygon([(2.1, 2.45), (3.8, 2.45), (3.5, 1.0), (2.4, 1.0)], fill="white", color=None)
    c.path([(2.1, 2.4), (2.4, 1.0), (3.5, 1.0), (3.8, 2.4)], color=INK, width=1.2)
    words(c, 2.95, 1.75, "hole", size=FINE)
    arrow(c, (3.4, 3.55), (9.9, 3.55), GREY, 1.6)
    words(c, 6.4, 3.9, "lorries", GREY, size=FINE)
    c.segment((9.8, 2.4), (13.2, 2.4), color=LIFE, width=2.0)
    room(c, 9.8, 1.4, 13.2, 2.4, tint(SAND, 0.25), None)
    c.polygon([(10.0, 2.4), (11.9, 2.4), (11.35, 3.4), (10.6, 3.4)], fill=tint(STUFF, 0.25), color=STUFF, width=1.0)
    house(c, 12.6, 2.4, 0.6, 0.45, chimney=False)
    words(c, 11.5, 1.0, "another town", size=FINE)
    words(c, 6.0, 0.35, "the plume is where it was", STUFF, size=FINE)
