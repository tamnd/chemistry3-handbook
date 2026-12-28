"""P10, Chapter 8: marked fish, a marked portion, and two ponds on paper."""

from _p10_inv import BLUE, FILL, FULL, GREEN, GREY, HOT, INK, WATER, Plot, bold, card, dot, figure, fish, ion, math, np, page, ring, spread, words

FISH = (8, 9, 9, 9, 8, 8, 8, 9, 8, 8, 9, 9, 9, 8, 8, 8, 9, 8, 8, 9, 8, 8, 9, 8, 8, 9, 8, 8, 8, 8, 8, 8, 8, 9, 8, 8)
POND_A = (1, 0, 2, 2, 1, 2, 1, 1, 3, 2, 2, 2, 1, 1, 2, 2, 1, 3, 2, 1, 3, 1, 2, 1, 1, 3, 0, 2, 0, 1, 3, 3, 2, 2, 1, 3)
POND_B = (6, 4, 3, 0, 1, 1, 6, 5, 5, 0, 0, 1, 7, 7, 5, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 2, 0, 0, 0, 2, 1, 1)


@figure("p10-08-fish-in-a-lake", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="A lake seen from above with 300 small fish, 60 of them black. A round net lies on it. In the net are 40 fish, and 8 of them are black.")
def lake(c):
    """P10, Chapter 8, fig:inv-lake."""
    page(c, FULL, 3.2)
    rng = np.random.default_rng(21)
    mx, my, a, b = 5.1, 4.05, 4.95, 3.85
    shore = [(mx + a * (1 + 0.03 * math.sin(3 * t)) * math.cos(t), my + b * (1 + 0.03 * math.cos(5 * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 90)[:-1]]
    c.polygon(shore, fill=WATER, color="#7C6F57", width=1.8, layer=FILL)
    at = []
    while len(at) < 300:
        gap = 0.36
        for _ in range(200000):
            p = (mx + a * (2 * rng.random() - 1), my + b * (2 * rng.random() - 1))
            if ((p[0] - mx) / (a - 0.35)) ** 2 + ((p[1] - my) / (b - 0.35)) ** 2 < 1 and all((p[0] - u) ** 2 + (1.45 * (p[1] - v)) ** 2 > gap**2 for u, v in at):
                at.append(p)
                if len(at) == 300:
                    break
        assert len(at) == 300, len(at)
    net = (6.7, 4.3)
    order = sorted(range(300), key=lambda n: math.dist(at[n], net))
    r = (math.dist(at[order[39]], net) + math.dist(at[order[40]], net)) / 2
    inside, outside = order[:40], order[40:]
    for n in range(300):                 # no fish lies on the ring of the net
        d = math.dist(at[n], net)
        if abs(d - r) < 0.21:
            to = r - 0.21 if n in inside else r + 0.21
            at[n] = (net[0] + (at[n][0] - net[0]) * to / d, net[1] + (at[n][1] - net[1]) * to / d)
    marked = {inside[n] for n in rng.permutation(40)[:8]} | {outside[n] for n in rng.permutation(260)[:52]}
    assert len(marked) == 60 and sum(n in marked for n in inside) == 8
    for n, p in enumerate(at):
        fish(c, *p, size=0.27, marked=n in marked, left=rng.random() < 0.5)
    c.circle(net, r, color=HOT, width=2.0)
    c.segment((net[0] + r * 0.9, net[1] + r * 0.44), (10.3, 6.3), color=HOT, width=1.4)
    for y, s, hue in ((7.0, bold("in the net"), HOT), (6.5, "40 fish, 8 black", INK), (6.0, "one of five", INK), (3.2, bold("in the lake"), INK), (2.7, "60 black ones", INK), (2.2, "are one of five:", INK), (1.7, "300 fish", INK)):
        words(c, 10.4, y, s, pos="right", color=hue)


@figure("p10-08-dilute-and-count", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four fields. The marked portion: 10 milligrams, ten orange discs, 1000 counts per minute for each milligram. The sample: mass unknown, thirty grey discs. Mixed: forty discs in all, ten of them orange. A crumb of the mixture: eight discs, two of them orange, 250 counts per minute for each milligram.")
def dilution(c):
    """P10, Chapter 8, fig:inv-dilute."""
    page(c, FULL, 2.7)
    rng = np.random.default_rng(9)
    fields = ((0.1, 2.2, "marked portion", (10, 0), ("10 mg", "1000 counts per", "minute in 1 mg")), (2.95, 3.0, "the sample", (0, 30), ("? mg", "0", "")),
              (6.6, 3.6, "mixed", (10, 30), ("10 mg + ? mg", "", "")), (10.85, 2.5, "a clean crumb", (2, 6), ("any mass", "250 counts per", "minute in 1 mg")))
    for k, (x, w, head, (hot, plain), text) in enumerate(fields):
        card(c, x, 2.2, x + w, 6.0)
        words(c, x + w / 2, 6.4, bold(head))
        side = {0: 0.5, 3: 0.9}.get(k, 0.0)
        at = spread(rng, (x + 0.35, 2.55 + side, x + w - 0.35, 5.65 - side), hot + plain, 0.44, tries=200000)
        for j in range(hot + plain):
            ion(c, *at[j], hot=j < hot)
        for j, s in enumerate(text):
            if s and s != "0":
                words(c, x + w / 2, 1.7 - 0.5 * j, s)
    words(c, 2.62, 4.1, "+", size="Large")
    c.arrow((6.03, 4.1), (6.53, 4.1), color=GREY, width=1.6)
    c.arrow((10.28, 4.1), (10.78, 4.1), color=GREY, width=1.6)


@figure("p10-08-loss-does-not-matter", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Mass found in milligrams against the share that was lost, from 0 to 90 percent. Full discs, from the dilution, stay at 30. Open rings, from the balance, fall in a straight row from 30 to 3.")
def flat(c):
    """P10, Chapter 8, fig:inv-loss."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.2, 1.3, 13.0, 6.35), (-3, 95), (0, 35))
    f.axes(xticks=range(0, 91, 10), yticks=(0, 10, 20, 30), xlabel="share that was lost on the way, \\%", ylabel="mass found, mg")
    found = 10 * (1000 / 250 - 1)
    assert found == 30
    for q in range(0, 91, 10):
        ring(c, *f.at(q, 30 * (1 - q / 100)), color=INK, r=0.16)
        dot(c, *f.at(q, found), color=HOT, r=0.11)
    f.text(48, 32.8, "from the dilution", color=HOT)
    f.text(47, 11.0, "from the balance", pos="left")


@figure("p10-08-check-mass-by-dilution", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four rows with four quantities each: the marked portion in milligrams, its counts per minute in one milligram, the same after the mixing, and the mass in the sample. A: 10, 500, 100, unknown. B: 20, 1000, 800, unknown. C: 5, 1000, unknown, 20 milligrams. D: unknown, 900, 300, 4.0 milligrams.")
def gaps(c):
    """P10, Chapter 8, fig:inv-check-dilution."""
    rows = (("A", 10, 500, 100, None), ("B", 20, 1000, 800, None), ("C", 5, 1000, None, 20), ("D", None, 900, 300, 4.0))
    whole = {"A": (10, 500, 100, 40), "B": (20, 1000, 800, 5), "C": (5, 1000, 200, 20), "D": (2, 900, 300, 4)}
    for name, *cells in rows:
        m, s, t, x = whole[name]
        assert abs(m * (s / t - 1) - x) < 1e-9
        assert all(u is None or u == v for u, v in zip(cells, whole[name], strict=True))
    page(c, FULL, 2.5)
    xs = (0.6, 3.0, 6.3, 9.5, 12.2)
    for x, (a, b) in zip(xs, (("", ""), ("marked portion", "mg"), ("before mixing", "counts/min in 1 mg"), ("after mixing", "counts/min in 1 mg"), ("in the sample", "mg")), strict=True):
        words(c, x, 6.0, bold(a) if a else "")
        words(c, x, 5.5, b, color=GREY, size="footnotesize")
    for k, row in enumerate(rows):
        y = 4.6 - 1.2 * k
        c.segment((0.2, y + 0.55), (13.2, y + 0.55), color="#D1D5DB", width=0.8)
        for x, v in zip(xs, row, strict=True):
            if v is None:
                card(c, x - 0.55, y - 0.33, x + 0.55, y + 0.33, color=HOT)
                words(c, x, y, "?", color=HOT)
            else:
                words(c, x, y, bold(v) if isinstance(v, str) else (f"{v:.1f}" if isinstance(v, float) else str(v)))


def pond(c, black):
    """300 fish in 36 squares."""
    assert sum(FISH) == 300 and sum(black) == 60 and all(b <= n for b, n in zip(black, FISH, strict=True))
    page(c, FULL, 3.6)
    rng = np.random.default_rng(1 + black[0])
    x0, y0, w, h = 0.75, 0.1, 2.1, 1.41
    c.polygon([(x0, y0), (x0 + 6 * w, y0), (x0 + 6 * w, y0 + 6 * h), (x0, y0 + 6 * h)], fill=WATER, color=None, layer=0)
    for k in range(7):
        c.segment((x0, y0 + k * h), (x0 + 6 * w, y0 + k * h), color=GREY, width=0.7 if 0 < k < 6 else 1.5)
        c.segment((x0 + k * w, y0), (x0 + k * w, y0 + 6 * h), color=GREY, width=0.7 if 0 < k < 6 else 1.5)
    for k in range(6):
        words(c, x0 + (k + 0.5) * w, y0 + 6 * h + 0.28, bold(str(k + 1)))
        words(c, x0 - 0.35, y0 + (5.5 - k) * h, bold(str(k + 1)))
    for n, (total, dark) in enumerate(zip(FISH, black, strict=True)):
        row, col = divmod(n, 6)
        cells = rng.permutation(9)[:total]
        for j, q in enumerate(cells):
            v, u = divmod(int(q), 3)
            x = x0 + col * w + (u + 0.5) * w / 3 + 0.09 * (rng.random() - 0.5)
            y = y0 + (5 - row) * h + (v + 0.5) * h / 3 + 0.1 * (rng.random() - 0.5)
            fish(c, x, y, size=0.37, marked=j < dark, left=rng.random() < 0.5)


@figure("p10-08-pond-a", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A pond with six rows and six columns of squares, numbered from 1 to 6. In each square are eight or nine fish, 300 in all. Sixty of them are black, and they lie in all parts of the pond, none to three in a square.")
def pond_a(c):
    """P10, Chapter 8, fig:inv-pond-a."""
    pond(c, POND_A)


@figure("p10-08-pond-b", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="A second pond with six rows and six columns of squares, numbered from 1 to 6, with 300 fish. Sixty of them are black, and most of these, 48, lie in the nine squares of the upper left corner.")
def pond_b(c):
    """P10, Chapter 8, fig:inv-pond-b."""
    corner = sum(POND_B[6 * r + k] for r in range(3) for k in range(3))
    assert corner == 48, corner
    pond(c, POND_B)
