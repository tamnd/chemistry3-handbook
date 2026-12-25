"""B1, Chapter 13, Section 1: the soup of six invented proteins, the four sieves and the column."""

import math

import numpy as np
from _b1 import MINUS, OILY, PLUS, PROTEIN, STRUT, badge, page, tint
from _b1_13 import GREY, PARTNER, SOUP, bead, body, diamond, edge, lines, protein, radius, words
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK

COLOURS = "real"
WATER = "#DCEBF7"
SIX = ("T", "A", "B", "C", "D", "E")


@figure("b1-13-opening-six-proteins", size=(FULL, 2.95), kind="drawing",
        alt="Six proteins drawn to one scale, with four lines of facts below each. T: 30 milligrams, 30 kilograms per mole, positive, oily patches, holds "
            "the partner. A: 800 mg, 110, positive, oily. B: 1200 mg, 26.6, negative, oily. C: 900 mg, 36, positive, not oily. D: 80 mg, 31.2, positive, "
            "oily. E: 1990 mg, 150, negative, not oily. T alone holds the partner.")
def opening(c):
    page(c, FULL, 2.95)
    x0, d = 3.6, 1.72
    c.rounded_rect(x0 - 0.83, 0.25, x0 + 0.83, 7.3, 0.15, fill=tint(PROTEIN, 0.9), color=None, layer=BACK)
    rows = (("in the soup, mg", 3.95), ("size, kg/mol", 3.25), ("charge at pH 7.5", 2.55), ("oily patches", 1.85), ("holds the partner", 1.15))
    for t, y in rows:
        words(c, (0.1, y), t, gap=0)
        c.segment((0.1, y + 0.35), (FULL * 2.54 - 0.1, y + 0.35), color="light", width=0.6)
    for k, n in enumerate(SIX):
        x = x0 + k * d
        mg, _, plus, oil, hold, kda = SOUP[n]
        protein(c, n, x + {"D": -0.05, "E": 0.1}.get(n, 0), 5.8, 0.55, partner=True, ground=tint(PROTEIN, 0.9))
        words(c, (x, 3.95), f"{mg}" if mg != 1990 else "1990", "ink", "center", 0)
        words(c, (x, 3.25), f"{kda:g}", "ink", "center", 0)
        badge(c, "plus" if plus else "minus", x, 2.55, 0.19)
        if oil:
            badge(c, "oily", x, 1.85, 0.19)
        else:
            words(c, (x, 1.85), "no", pos="center", gap=0)
        if hold:
            diamond(c, x, 1.15, 0.2)
        else:
            words(c, (x, 1.15), "no", pos="center", gap=0)
    words(c, (x0, 0.55), "wanted", PROTEIN, "center", 0)


def tunnels(c, x, y, r, n=7, width=5.0, seed=1):
    """A round bead with narrow tunnels from its edge to the inside."""
    bead(c, x, y, r)
    rng = np.random.default_rng(seed)
    for k in range(n):
        a = 2 * math.pi * k / n + rng.uniform(-0.12, 0.12)
        side = 0.25 * (-1) ** k
        pts = [(x + r * f * math.cos(a + side * b), y + r * f * math.sin(a + side * b)) for f, b in ((1.03, 0), (0.8, 0.5), (0.6, -0.4), (0.38, 0.6))]
        c.path(pts, color="white", width=width)


@figure("b1-13-one-property-one-sieve", size=(FULL, 3.45), kind="drawing",
        alt="A table with four rows and drawings. Size: a bead with tunnels, a small protein in a tunnel and a large one outside; nothing holds, the small one "
            "comes out last. Charge: a bead with minus signs holds a positive protein; more salt takes it off. Oil: a bead with oily groups holds an oily "
            "patch; less salt takes it off. Partner: a bead with small molecules, one of them in the notch of T; free partner takes it off.")
def four(c):
    page(c, FULL, 3.45)
    x1, x2, x3 = 0.15, 6.1, 10.0
    for x, t in ((x1, "property"), (3.1, "the bead"), (x2, "what the protein does"), (x3, "to get it off")):
        words(c, (x, 8.4), t, gap=0)
    c.segment((0.1, 8.1), (13.36, 8.1), color="muted", width=0.8)
    text = (("size", ["The small one goes into", "the tunnels and comes last."], ["nothing: all of them", "come out by themselves"]),
            ("charge", ["The positive one is held", "by the minus charges."], ["more salt,", "or another pH"]),
            ("oil", ["The oily patch lies", "on the oily groups."], ["less salt"]),
            ("partner", ["The one that fits", "is held, and no other."], ["much free", "partner"]))
    for k, (name, what, off) in enumerate(text):
        y = 7.1 - 2.0 * k
        words(c, (x1, y), name, "ink", gap=0)
        lines(c, (x2, y), what, "ink", gap=0)
        lines(c, (x3, y), off, "ink", gap=0)
        if k:
            c.segment((0.1, y + 1.0), (13.36, y + 1.0), color="light", width=0.7)
        bx, by, r = 2.95, y - 0.05, 0.85
        if name == "size":
            tunnels(c, bx, by, r, 7, 6.0)
            body(c, "", bx + 0.33, by + 0.60, 0.15, PROTEIN)
            body(c, "", bx + 1.75, by, 0.55, GREY)
        else:
            bead(c, bx, by, r)
            for a in (-60, -30, 0, 30, 60):
                p = (bx + r * math.cos(math.radians(a)), by + r * math.sin(math.radians(a)))
                if name == "charge":
                    badge(c, "minus", *p, 0.14)
                else:
                    q = (bx + 1.25 * r * math.cos(math.radians(a)), by + 1.25 * r * math.sin(math.radians(a)))
                    c.segment(p, q, color=OILY if name == "oil" else GREY, width=2.4 if name == "oil" else 1.0)
                    if name == "partner":
                        diamond(c, *q, 0.12)
            s = 0.46
            if name == "partner":
                protein(c, "T", bx + 1.25 * r + 0.42, by, s, turn=145, b=0.10)
                diamond(c, bx + 1.25 * r, by, 0.12)
            else:
                protein(c, "T", bx + (1.0 * r + 0.62 if name == "charge" else 1.25 * r + 0.52), by, s, turn=15 if name == "charge" else -135, b=0.10)


PROTEINS = {"E": GREY, "T": PROTEIN}


@figure("b1-13-field-column", size=(FULL, 3.1), kind="apparatus",
        alt="The same glass column with beads three times. First, a mixed band stands at the top. Then, two bands stand apart, the grey one lower. Last, the "
            "grey one has left the column and lies in the second of five small tubes, and the green one stands near the end of the column.")
def column(c):
    page(c, FULL, 3.1)
    rng = np.random.default_rng(13)
    beads = [(0.12 + 0.24 * (i % 5) + (0.12 if j % 2 else 0) - (0.0), 0.11 + 0.205 * j) for j in range(21) for i in range(5) if not (j % 2 and i == 4)]
    states = (("start", {"E": 4.15, "T": 4.15}), ("a little later", {"E": 2.0, "T": 3.2}), ("later still", {"T": 0.75}))
    for k, (name, where) in enumerate(states):
        x, y = 0.75 + 4.6 * k, 2.0
        w, h = 1.2, 4.35
        c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=WATER, color=None)
        for p, h0 in where.items():
            t = 0.36
            c.polygon([(x, y + h0 - t), (x + w, y + h0 - t), (x + w, y + h0 + t * 0.55), (x, y + h0 + t * 0.55)],
                      fill=tint(PROTEINS[p], 0.45) if len(where) < 2 or where["E"] != where["T"] else "#7C9A9A", color=None)
        for bx, by in beads:
            c.circle((x + bx, y + by), 0.085, n=20, fill="#F3EFE6", color="#A8A29E", width=0.4)
        c.path([(x, y + h + 0.6), (x, y), (x + 0.5, y - 0.3), (x + 0.5, y - 0.65)], color="ink", width=1.2)
        c.path([(x + w, y + h + 0.6), (x + w, y), (x + w - 0.5, y - 0.3), (x + w - 0.5, y - 0.65)], color="ink", width=1.2)
        c.polygon([(x + 0.03, y + h), (x + w - 0.03, y + h), (x + w - 0.03, y + h + 0.42), (x + 0.03, y + h + 0.42)], fill=WATER, color=None)
        for i in range(5):
            u = x + 0.6 + (i - (0, 1, 3)[k]) * 0.52
            level = {0: 0.0, 1: 0.32 if i < 1 else 0.0, 2: 0.32 if i < 3 else 0.0}[k]
            if level:
                c.polygon([(u - 0.17, 0.4), (u + 0.17, 0.4), (u + 0.17, 0.4 + level), (u - 0.17, 0.4 + level)],
                          fill=tint(GREY, 0.45) if (k, i) == (2, 1) else WATER, color=None)
            c.path([(u - 0.17, 1.05), (u - 0.17, 0.4), (u + 0.17, 0.4), (u + 0.17, 1.05)], color="ink", width=0.9)
        words(c, (x + w / 2, 7.4), name, "ink", "center", 0)
        if k == 0:
            words(c, (x + w, y + 4.05), "E and T", "ink")
            words(c, (x + w, y + 2.3), "beads", gap=4)
            words(c, (x + w, y + 4.75), "liquid", gap=4)
        for p, h0 in where.items():
            if k:
                words(c, (x + w, y + h0 - 0.05), p, PROTEINS[p])
        if k == 2:
            words(c, (x + 0.6 - 1.04, 0.38), "E", GREY, "below", 1)


@figure("b1-13-small-ones-take-longer", size=(0.95 * FULL, 3.0), kind="particles",
        alt="Three large beads with narrow tunnels. A grey path of a large protein runs nearly straight down between the beads. A green path of a small protein "
            "goes from bead to bead, into a tunnel and out again each time, so that it is much longer.")
def longer(c):
    page(c, 0.95 * FULL, 3.0)
    w = 0.95 * FULL * 2.54
    c.rounded_rect(0.1, 0.1, w - 0.1, 7.5, 0.15, fill=WATER, color=None, layer=BACK)
    spots = ((3.6, 5.45, 1.55, 1), (8.6, 4.0, 1.7, 4), (3.7, 1.95, 1.45, 6))
    holes = {}
    for bx, by, r, seed in spots:
        bead(c, bx, by, r, width=1.2)
        for a in range(0, 360, 45):
            u = math.radians(a + 8 * seed)
            pts = [(bx + r * f * math.cos(u + v), by + r * f * math.sin(u + v)) for f, v in ((1.03, 0), (0.82, 0.12), (0.62, -0.1), (0.42, 0.15))]
            c.path(pts, color=WATER, width=9.0)
            holes[bx, by, a] = pts
    big = [(6.15, 7.1), (6.0, 6.0), (6.05, 4.6), (6.0, 3.0), (6.15, 1.6), (6.1, 0.55)]
    c.path(big, color=GREY, width=1.8, dash="dashed")
    for y in (6.55, 0.95):
        body(c, "", 6.1, y, 0.42, GREY)

    def near(b, a, inside=3):
        pts = holes[spots[b][0], spots[b][1], a]
        return pts[: inside + 1]
    a = near(0, 0)
    b = near(1, 135)
    d = near(2, 0)
    small = [(5.3, 7.15), (5.5, 6.4), *a, *[(p[0] + 0.07, p[1] - 0.1) for p in reversed(a)], (6.4, 5.1), *b, *[(p[0] - 0.02, p[1] - 0.12) for p in reversed(b)],
             (6.4, 3.4), *d, *[(p[0] + 0.03, p[1] - 0.12) for p in reversed(d)], (5.45, 1.5), (5.3, 0.5)]
    c.path(small, color=PROTEIN, width=1.4)
    for p in (small[0], a[3], b[3], d[3], small[-1]):
        body(c, "", *p, 0.15, PROTEIN)
    lines(c, (10.45, 6.3), ["large:", "the street only"], GREY, gap=0)
    lines(c, (10.45, 1.3), ["small: into", "the tunnels", "and out again"], PROTEIN, gap=0)


@figure("b1-13-held-by-charge", size=(FULL, 2.6), kind="particles",
        alt="Two panels, each with the edge of a bead that has six minus charges. Left, little salt: a positive protein sits on the bead, its three plus "
            "charges beside minus charges, and few small ions are in the water. Right, much salt: small plus ions sit at all six minus charges, many ions "
            "are in the water, and the protein swims free.")
def held(c):
    page(c, FULL, 2.6)
    rng = np.random.default_rng(5)
    for k, title in enumerate(("little salt: held", "much salt: free")):
        x0 = 0.15 + 6.75 * k
        c.rounded_rect(x0, 0.15, x0 + 6.35, 5.9, 0.12, fill=WATER, color=None, layer=BACK)
        words(c, (x0 + 3.2, 6.25), title, "ink", "center", 0)
        cx, cy, r = x0 - 1.9, 3.0, 3.6
        t = np.radians(np.linspace(-45, 45, 40))
        arc = [(cx + r * math.cos(u), cy + r * math.sin(u)) for u in t if cx + r * math.cos(u) >= x0]
        c.polygon([(x0, arc[0][1]), *arc, (x0, arc[-1][1])], fill="#F3EFE6", color="#A8A29E", width=1.0)
        ends = [math.radians(a) for a in (-40, -24, -8, 8, 24, 40)]
        spots = [(cx + r * math.cos(u), cy + r * math.sin(u)) for u in ends]
        px, py = (x0 + 2.82, 3.0) if not k else (x0 + 4.75, 2.6)
        taken = [(px, py, 1.25)]
        for i, (u, p) in enumerate(zip(ends, spots)):
            badge(c, "minus", *p, 0.19)
            if k or i in (0, 5):
                q = (cx + (r + 0.42) * math.cos(u), cy + (r + 0.42) * math.sin(u))
                badge(c, "plus", *q, 0.13)
                taken.append((*q, 0.3))
            else:
                taken.append((*p, 0.35))
        pts = body(c, "T", px, py, 0.82, PROTEIN)
        for a in (143, 180, 217) if not k else (100, 150, 200):
            badge(c, "plus", *edge(pts, px, py, a), 0.17)
        n, done = (4, 0) if not k else (22, 0)
        while done < n:
            q = (rng.uniform(x0 + 0.4, x0 + 6.0), rng.uniform(0.45, 5.6))
            if math.hypot(q[0] - cx, q[1] - cy) < r + 0.75 or any(math.hypot(q[0] - a, q[1] - b) < d + 0.2 for a, b, d in taken):
                continue
            badge(c, "plus" if done % 2 else "minus", *q, 0.13)
            taken.append((*q, 0.25))
            done += 1
    words(c, (0.3, 3.0), "bead", gap=0)


SHAPES = {"K": 0.80, "M": 0.33, "N": 0.62, "L": 0.20}     # radius in cm; the tunnel is 0.9 wide


@figure("b1-13-check-first-out", size=(0.9 * FULL, 2.2), kind="particles",
        alt="Left, a part of a bead with one tunnel, 0.9 units wide. Right, four proteins at the same scale: K is 1.6 wide, M 0.66, N 1.24 and L 0.4. K and N are "
            "wider than the tunnel, M and L are narrower.")
def first_out(c):
    page(c, 0.9 * FULL, 2.2)
    c.polygon([(0.15, 0.3), (3.3, 0.3), (3.3, 5.3), (0.15, 5.3)], fill="#F3EFE6", color=None)
    c.segment((3.3, 0.3), (3.3, 5.3), color="#A8A29E", width=1.2)
    t = 0.45
    c.polygon([(0.7, 2.8 - t), (3.36, 2.8 - t), (3.36, 2.8 + t), (0.7, 2.8 + t)], fill="#FFFFFF", color=None)
    c.path([(3.3, 2.8 + t), (0.7, 2.8 + t), (0.7, 2.8 - t), (3.3, 2.8 - t)], color="#A8A29E", width=1.2)
    words(c, (1.75, 4.6), "bead", pos="center", gap=0)
    words(c, (1.95, 2.8), "tunnel", pos="center", gap=0)
    for x, (n, r) in zip((4.8, 6.7, 8.5, 10.2), SHAPES.items()):
        body(c, n, x, 2.8, r, GREY, letter=r > 0.3)
        words(c, (x, 1.75), n if r <= 0.3 else "", pos="center", gap=0)
    assert SHAPES["N"] > t > SHAPES["M"] and radius(240, 1.0) == 2.0


_ = (MINUS, PLUS, PARTNER, STRUT)
