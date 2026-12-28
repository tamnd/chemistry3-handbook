"""P8, Chapters 12 and 13: two wrong ideas, the milestone, the first problem and the summary of Chapter 13."""

from _p8_12 import (BACK, BLUE, COAT, EDGE, FILL, FULL, GREY, MAIN, MARK, MUD, OIL, OILEDGE, ORANGE, RED, SOOT, WATER, Paper, arrow, bubble, cells, cross, dot, figure, foam, grain, hairs,
                    hook, math, page, polar, random, scatter, smooth, soap, tint, tumbler, words)

SEA = tint(WATER, 0.75)
FAT = tint(OIL, 0.45)


def fat(c, x, y, r, oil=True, layer=FILL, width=1.0):
    c.circle((x, y), r, color=OILEDGE if oil else EDGE, width=width, fill=FAT if oil else tint(WATER, 0.5), layer=layer)


@figure("p8-12-error-foam-cleans", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures of a plate with a yellow spot of fat under water with foam on top. Left, arrows go from the foam to the fat, with a red cross. Right, soaps from the water stand at the edge of the fat, which rolls up and lets drops go, with a "
            "green hook.")
def cleans(c):
    page(c, FULL, 2.6)
    for x, good in ((0.35, False), (6.95, True)):
        w = 6.15
        c.path([(x, 1.35), (x + w, 1.35), (x + w, 4.3), (x, 4.3)], closed=True, color=None, fill=SEA, layer=BACK)
        c.path([(x, 1.1), (x + w, 1.1), (x + w, 1.35), (x, 1.35)], closed=True, color="ink", width=0.8, fill="#E5E7EB", layer=FILL)
        box = (x, 4.3, x + w, 5.75)
        foam(c, box, scatter(random.Random(2), 40, box, 0.38), wall=0.012, corner=0.05, relax=3)
        m = x + w / 2
        if good:
            r = 0.78
            c.path([polar((m, 1.35 + 0.55), a, r) for a in range(-44, 225, 4)], closed=True, color=OILEDGE, width=1.0, fill=FAT, layer=FILL)
            for a in range(-28, 209, 20):
                soap(c, polar((m, 1.9), a, r + 0.04), a + 180, -1, 0.38, 0.08, corners=3, swing=0.02, width=0.9)
            for u, v in ((-1.9, 1.35), (1.75, 1.75)):
                fat(c, m + u, 1.35 + v, 0.27)
                for k in range(8):
                    soap(c, polar((m + u, 1.35 + v), 45 * k + 10, 0.31), 45 * k + 190, -1, 0.2, 0.07, corners=2, swing=0.0, width=0.8)
            for u, v, a in ((-2.6, 0.5, 40), (2.6, 0.7, 120), (-0.75, 2.45, 80), (0.95, 2.4, 200), (2.4, 2.45, 20)):
                soap(c, (m + u, 1.35 + v), a, -1, 0.34, 0.08, corners=3, swing=0.02, width=0.9)
            hook(c, x + 0.35, 0.62)
            words(c, x + 0.75, 0.62, "The water does it, at the edge.", pos="right", size="small")
        else:
            c.path([(m - 1.5, 1.35), (m - 1.2, 1.75), (m - 0.5, 1.95), (m + 0.5, 1.95), (m + 1.2, 1.75), (m + 1.5, 1.35)], closed=True, color=OILEDGE, width=1.0, fill=FAT, layer=FILL)
            for u in (-1.2, 0, 1.2):
                arrow(c, (m + 1.5 * u, 4.2), (m + 0.75 * u, 2.2), GREY, 2.0, layer=MARK)
            cross(c, x + 0.35, 0.62)
            words(c, x + 0.75, 0.62, "The foam does it.", pos="right", size="small")
        words(c, m, 1.6 if not good else 1.95, "fat", size="small", colour="#6B4E0A")
        c.segment((x, 4.3), (x, 1.1), color="#57606B", width=1.2)
        c.segment((x + w, 4.3), (x + w, 1.1), color="#57606B", width=1.2)
    words(c, 6.73, 6.2, "foam", size="small")


@figure("p8-12-error-equal-shares", size=(FULL, 2.7), kind="drawing",
        alt="Three squares. Milk: a few yellow drops in blue water, 4 percent. Mayonnaise: yellow drops pressed into boxes with thin blue walls, 80 percent. Butter: a few blue drops in yellow fat, about 16 percent.")
def shares(c):
    page(c, FULL, 2.7)
    s = 3.75
    for k, (t, u) in enumerate((("milk", "4 \\% drops of fat"), ("mayonnaise", "80 \\% drops of oil"), ("butter", "16 \\% drops of water"))):
        x, y = 0.35 + 4.5 * k, 1.5
        c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color=None, fill=SEA if k < 2 else FAT, layer=BACK)
        if k == 1:
            sites = scatter(random.Random(5), 26, (x, y, x + s, y + s), 0.6)
            area = 0.0
            rooms = [q for q in (bubble(p, 0.033, 0.16) for p in cells(sites, (x, y, x + s, y + s), 5)) if q]
            for q in rooms:
                area += abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1], strict=True))) / 2
                c.path(q, closed=True, color=OILEDGE, width=0.8, fill=FAT, layer=FILL)
            assert 0.76 < area / s ** 2 < 0.84, area / s ** 2
        else:
            share, r, seed = ((0.04, 0.142, 3), None, (0.16, 0.235, 6))[k]
            n = round(share * s * s / (math.pi * r * r))
            assert abs(n * math.pi * r * r / s ** 2 / share - 1) < 0.06
            for p in scatter(random.Random(seed), n, (x + r + 0.05, y + r + 0.05, x + s - r - 0.05, y + s - r - 0.05), 2.4 * r, 9000):
                fat(c, *p, r, k == 0)
        c.path([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], closed=True, color="muted", width=0.9, layer=MARK)
        words(c, x + s / 2, 0.98, t)
        words(c, x + s / 2, 0.45, u, colour="mutedtext", size="small")
    for x, t in ((0.35, "in water"), (4.85, "in water"), (9.35, "in fat")):
        words(c, x + s / 2, 5.65, t, size="small")
    words(c, 13.1, 6.35, "The painted area has the share of the volume.", pos="left", colour="mutedtext", size="small")


@figure("p8-12-two-questions", size=(FULL, 2.8), kind="drawing",
        alt="Two pictures. Left, a tube with white powder in a flask of cold liquid nitrogen, small molecules on the grains and a question mark for the floor. Right, a tank of salt water between two plates with plus and minus; balls with minus signs "
            "walk towards the plus, and two balls stick, with a question mark for the salt.")
def questions(c):
    page(c, FULL, 2.8)
    # the powder
    x, y = 0.9, 1.15
    c.path([(x, y), (x + 4.4, y), (x + 4.4, y + 3.4), (x, y + 3.4)], closed=True, color=None, fill="#DCEEF8", layer=BACK)
    c.path([(x - 0.12, y + 4.3), (x - 0.12, y - 0.12), (x + 4.52, y - 0.12), (x + 4.52, y + 4.3)], color="#57606B", width=2.6)
    a, b = x + 0.85, x + 3.55
    c.path([(a, 6.75), (a, y + 0.45), (b, y + 0.45), (b, 6.75)], color="ink", width=1.4, fill=None, layer=MARK)
    c.path([(a, y + 0.45), (b, y + 0.45), (b, y + 3.7), (a, y + 3.7)], closed=True, color=None, fill="white", layer=FILL)
    rnd = random.Random(7)
    r = 0.3
    spots = [(a + r + 0.02 + 0.53 * i + 0.26 * (j % 2), y + 0.45 + r + 0.03 + 0.5 * j) for j in range(4) for i in range(5 - (j % 2))]
    for p in spots:
        for k in range(12):
            q = polar(p, 30 * k + 10, r + 0.05)
            if a + 0.06 < q[0] < b - 0.06 and all(math.dist(q, s) > r + 0.03 for s in spots if s != p):
                c.circle(q, 0.045, color=BLUE, fill=BLUE, width=0.3, layer=MARK)
        grain(c, *p, r - 0.02, GREY, 0.75, layer=MAIN)
    for _ in range(9):
        c.circle((rnd.uniform(a + 0.2, b - 0.2), rnd.uniform(y + 3.0, 6.6)), 0.045, color=BLUE, fill=BLUE, width=0.3, layer=MARK)
    words(c, 5.6, 5.95, ["nitrogen", "gas"], pos="right", size="small", line=0.36)
    c.segment((5.5, 5.95), (b - 0.3, 5.7), color="muted", width=0.6)
    words(c, x + 2.2, 0.45, "how many m² in a gram?")
    # the balls
    u, v = 7.9, 1.03
    c.path([(u, v), (u + 5.0, v), (u + 5.0, v + 3.9), (u, v + 3.9)], closed=True, color=None, fill=SEA, layer=BACK)
    tumbler(c, u, v, 5.0, 4.5)
    for s, t, k in ((u + 0.25, "+", RED), (u + 4.55, "−", BLUE)):
        c.path([(s, v + 0.35), (s + 0.2, v + 0.35), (s + 0.2, 6.1), (s, 6.1)], closed=True, color=k, width=0.9, fill=tint(k, 0.6), layer=MARK)
        words(c, s + 0.1, 6.5, t, colour=k)
    for p in ((u + 1.55, v + 3.2), (u + 2.9, v + 2.45), (u + 1.7, v + 1.6), (u + 3.7, v + 3.35)):
        grain(c, *p, 0.3, SOOT, 0.55)
        for k in range(6):
            q = polar(p, 60 * k + 30, 0.42)
            c.segment((q[0] - 0.06, q[1]), (q[0] + 0.06, q[1]), color=RED, width=1.1, layer=MARK)
        arrow(c, (p[0] - 0.52, p[1]), (p[0] - 1.0, p[1]), "ink", 1.4)
    for s in (-0.3, 0.3):
        grain(c, u + 3.45 + s, v + 0.85, 0.3, SOOT, 0.55)
    words(c, u + 2.5, 0.45, "at which salt do they clump?")


KINDS = ((ORANGE, "dot", "amidine", 0.21, 0.24, ((0.05, 1.27), (0.10, 0.589), (0.15, 0.476), (0.25, 0.218), (0.35, 0.049), (0.5, 0.046), (1.0, 0.015))),
         (BLUE, "square", "sulfate", 0.39, 0.50, ((0.05, 11.3), (0.1, 6.37), (0.15, 4.85), (0.25, 3.18), (0.35, 0.98), (0.45, 0.80), (0.50, 0.47), (1.0, 0.079))))


def meet(pts):
    """Where the needed salt is the salt that is there, on a straight line between two points of the log-log picture."""
    for (a, p), (b, q) in zip(pts, pts[1:], strict=False):
        u, v = math.log(p / a), math.log(q / b)
        if u > 0 >= v:
            return a * (b / a) ** (u / (u - v))
    raise ValueError(pts)


for _k in KINDS:
    assert abs(meet(_k[5]) / _k[4] - 1) < 0.03, meet(_k[5])


@figure("p8-12-two-crossings", size=(FULL, 3.4), kind="graph",
        alt="A graph with both scales in steps of ten: needed salt against the salt in the glass. A straight rising line means needed is equal to there. The orange points of the amidine balls fall across it at 0.24 mol/L, the blue points of the sulfate "
            "balls at 0.50. Below, bars mark the measured salts 0.21 and 0.39 mol/L.")
def crossings(c):
    page(c, FULL, 3.4)
    p = Paper(c, (1.7, 12.7), (2.1, 7.6), (0.04, 1.2), (0.01, 20), xlog=True, ylog=True)
    p.left([0.01, 0.1, 1, 10], "salt that is needed, in mol/L", grid=True)
    p.bottom([0.05, 0.1, 0.2, 0.5, 1], "", grid=True)
    words(c, 7.2, 1.3, "salt in the glass, in mol/L")
    c.segment(p.at(0.04, 0.04), p.at(1.2, 1.2), color="ink", width=1.4)
    words(c, *p.at(0.048, 0.019), "needed is equal to there", pos="right", size="small")
    c.segment(p.at(0.075, 0.025), p.at(0.085, 0.08), color="muted", width=0.7)
    for k, mark, name, fast, own, pts in KINDS:
        c.path([p.at(*q) for q in pts], color=k, width=1.6)
        for q in pts:
            dot(c, p.at(*q), mark, k)
        dot(c, p.at(own, own), "ring", k, 0.18)
        x, y = p.at(own, own)
        words(c, x + (0.3 if name == "sulfate" else 0.28), y + (0.28 if name == "sulfate" else 0.36), f"{own:.2f}", pos="right", colour=k)
    y = 0.62
    a, b, e = (p.at(v, 1)[0] for v in (0.21, 0.39, 1.2))
    c.path([(a, y - 0.14), (e, y - 0.14), (e, y + 0.14), (a, y + 0.14)], closed=True, color=ORANGE, width=0.9, fill=tint(ORANGE, 0.7), layer=FILL)
    c.path([(b, y - 0.45), (e, y - 0.45), (e, y - 0.17), (b, y - 0.17)], closed=True, color=BLUE, width=0.9, fill=tint(BLUE, 0.7), layer=FILL)
    words(c, a - 0.15, y, "0.21", pos="left", colour=ORANGE, size="small")
    words(c, b - 0.15, y - 0.33, "0.39", pos="left", colour=BLUE, size="small")
    words(c, 1.0, y - 0.1, "measured: fast from here", pos="right", size="small")
    words(c, *p.at(0.056, 0.42), "amidine", pos="right", colour=ORANGE)
    words(c, *p.at(0.105, 9.5), "sulfate", pos="right", colour=BLUE)


def pot(c, x, y, w, h):
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.8, fill=SEA, layer=BACK)


@figure("p8-12-problem-five-guards", size=(FULL, 2.2), kind="drawing",
        alt="Five square pictures. Clay: thin plates with minus signs. Ink: small black grains with green hairs. Milk: a ball with short green hairs. Mayonnaise: yellow drops with a skin. Whipped cream: a bubble with fat balls around it.")
def five(c):
    page(c, FULL, 2.2)
    s = 2.4
    for k, t in enumerate(("clay", "ink", "milk", "mayonnaise", "whipped cream")):
        x, y = 0.3 + 2.62 * k, 1.1
        m = (x + s / 2, y + s / 2)
        pot(c, x, y, s, s + 0.9)
        m = (m[0], m[1] + 0.45)
        if k == 0:
            for u, v, a in ((-0.45, 0.85, 12), (0.35, 0.15, -18), (-0.4, -0.55, 25), (0.5, -1.05, -5)):
                p = (m[0] + u, m[1] + v)
                e = polar(p, a, 0.5), polar(p, a + 180, 0.5)
                c.segment(*e, color=MUD, width=3.4)
                for d in (-0.32, 0, 0.32):
                    for side in (90, -90):
                        q = polar(polar(p, a, d), a + side, 0.17)
                        c.segment((q[0] - 0.05, q[1]), (q[0] + 0.05, q[1]), color=RED, width=1.0, layer=MARK)
        elif k == 1:
            for u, v, z in ((-0.5, 0.8, 1), (0.55, 0.35, 2), (-0.45, -0.45, 3), (0.5, -0.95, 4)):
                grain(c, m[0] + u, m[1] + v, 0.24, "#1F2937", 0.25, layer=MARK)
                hairs(c, m[0] + u, m[1] + v, 0.24, 16, 0.24, z, width=1.0)
        elif k == 2:
            for u, v, z in ((-0.35, 0.65, 5), (0.35, -0.7, 6)):
                grain(c, m[0] + u, m[1] + v, 0.52, GREY, 0.72, layer=MARK)
                hairs(c, m[0] + u, m[1] + v, 0.52, 34, 0.16, z, width=0.9)
        elif k == 3:
            for u, v, r in ((-0.52, 0.9, 0.56), (0.55, 0.62, 0.48), (-0.55, -0.42, 0.55), (0.56, -0.62, 0.5), (-0.3, -1.3, 0.24)):
                fat(c, m[0] + u, m[1] + v, r)
                c.circle((m[0] + u, m[1] + v), r, color=COAT, width=2.0, layer=MAIN)
        else:
            c.circle(m, 0.68, color=EDGE, width=1.0, fill="#F4F9FD", layer=FILL)
            for i in range(13):
                fat(c, *polar(m, 360 * i / 13, 0.82), 0.185, layer=MARK)
            words(c, *m, "air", size="small")
        words(c, x + s / 2, 0.7, t, size="small")


@figure("p8-12-summary-guards", size=(FULL, 2.8), kind="drawing",
        alt="Four squares, each with a guard, and below it what takes it away. A charge: two grains with minus signs, salt. A coat: two grains with green hairs, bad water or gaps. A skin of grains: a drop ringed by grains, an angle that is wrong. "
            "A net: threads from wall to wall, a push or warmth.")
def summary(c):
    page(c, FULL, 2.8)
    s = 3.0
    for k, (t, u) in enumerate((("a charge", ["salt"]), ("a coat of chains", ["bad water, gaps"]), ("a skin of grains", ["a wrong angle"]), ("a net", ["a push, or warmth"]))):
        x, y = 0.3 + 3.29 * k, 2.1
        pot(c, x, y, s, s)
        m = (x + s / 2, y + s / 2)
        if k < 2:
            for e, z in ((-1, 3), (1, 8)):
                p = (m[0] + 0.74 * e, m[1] + 0.35 * e)
                grain(c, *p, 0.42, SOOT, 0.5, layer=MARK)
                if k:
                    hairs(c, *p, 0.42, 26, 0.3, z, width=1.1)
                else:
                    for i in range(10):
                        q = polar(p, 36 * i, 0.56)
                        c.segment((q[0] - 0.065, q[1]), (q[0] + 0.065, q[1]), color=RED, width=1.3, layer=MARK)
        elif k == 2:
            fat(c, *m, 0.95)
            words(c, *m, "oil", size="small")
            for i in range(17):
                grain(c, *polar(m, 360 * i / 17, 0.95), 0.17, MUD, 0.35, layer=MARK)
        else:
            rnd = random.Random(9)
            spots = scatter(rnd, 26, (x + 0.25, y + 0.25, x + s - 0.25, y + s - 0.25), 0.45)
            spots += [(x, y + v) for v in (0.7, 1.6, 2.4)] + [(x + s, y + v) for v in (0.5, 1.4, 2.3)]
            links = {tuple(sorted((i, j))) for i, p in enumerate(spots) for j in sorted(range(len(spots)), key=lambda j, p=p: math.dist(p, spots[j]))[1:4]}
            for i, j in sorted(links):
                p, q = spots[i], spots[j]
                a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) + 90
                h = polar(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), a, rnd.uniform(-0.08, 0.08))
                c.path(smooth([p, h, q], 8), color=COAT, width=1.3)
            for p in spots:
                c.circle(p, 0.06, color=COAT, fill=COAT, width=0.4, layer=MARK)
        words(c, m[0], y + s + 0.35, t)
        arrow(c, (m[0], y - 0.12), (m[0], y - 0.72), RED, 1.6)
        words(c, m[0], 0.95, u, colour=RED, size="small")
    words(c, 6.73, 0.35, "The arrows show what takes the guard away.", colour="mutedtext", size="small")
