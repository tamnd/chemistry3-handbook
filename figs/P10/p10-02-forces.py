"""P10, Chapter 2: nuclei drawn as balls, ladders and hills. The drawings are models and not to scale; the places of the balls come from a small program that keeps the protons apart."""

from itertools import pairwise

from _p10_nls import BAD, BETA, CAPTURE, FILL, FULL, GREY, INK, LABEL, MARK, PALE, PROTON, RUST, TEAL, W, ball, card, figure, math, np, nucleus, page, sites, spread, tint, wave, way, words

COLOURS = "real"


def key(c, x, y, r=0.17, dx=2.0):
    """The two kinds of ball with their names."""
    ball(c, x, y, r, True)
    words(c, x + 0.32, y, "proton", pos="right")
    ball(c, x + dx, y, r, False)
    words(c, x + dx + 0.32, y, "neutron", pos="right")


@figure("p10-02-two-forces", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Two discs packed with 61 balls each, 24 of them protons with a plus sign. The same proton at the edge is marked in both. Left, short thick teal bars join it to the few balls that touch it. Right, thin red lines run to it from every other proton of the disc.")
def two_forces(c):
    """P10, Chapter 2, fig:nls-two-forces."""
    page(c, FULL, 2.75)
    r, n, z = 0.29, 61, 24
    pts, has = spread(n, z)
    mark = max((k for k in range(n) if has[k]), key=lambda k: pts[k][0] * 0.8 + pts[k][1])
    for x, strong in ((3.3, True), (10.1, False)):
        y = 3.95
        at = [(x + 2 * r * u, y + 2 * r * v) for u, v in pts]
        for (u, v), p in zip(at, has, strict=True):
            ball(c, u, v, r, p, edge=GREY, width=0.5, layer=FILL)
        a = at[mark]
        count = 0
        for k, b in enumerate(at):
            d = math.hypot(a[0] - b[0], a[1] - b[1])
            if k == mark or (strong and d > 2.05 * r) or (not strong and not has[k]):
                continue
            count += 1
            f = 0.42 * r / d if strong else 0.0
            c.segment((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])), (b[0] - f * (b[0] - a[0]), b[1] - f * (b[1] - a[1])), color=TEAL if strong else BAD, width=3.2 if strong else 0.8, layer=MARK)
        assert count < 6 if strong else count == z - 1
        c.circle(a, 1.12 * r, color=INK, width=2.4, layer=LABEL)
        words(c, x, 1.0, "strong pull: neighbours only" if strong else "electric push: every proton")
    key(c, 4.75, 0.35)


@figure("p10-02-neutrons-as-spacers", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="Two clusters of balls. Left, 20 protons with plus signs and 20 neutrons, close together. Right, the same 20 protons with 28 neutrons in a larger cluster, where the protons stand further apart.")
def spacers(c):
    """P10, Chapter 2, fig:nls-spacers."""
    page(c, FULL, 2.45)
    r = 0.29
    mean = []
    for x, n, text in ((3.5, 40, "20 protons, 20 neutrons"), (9.95, 48, "20 protons, 28 neutrons")):
        out, has = nucleus(c, x, 3.85, r, n, 20)
        p = [q for q, h in zip(out, has, strict=True) if h]
        mean.append(np.mean([math.dist(a, b) for i, a in enumerate(p) for b in p[:i]]))
        words(c, x, 1.0, text)
    assert mean[1] > 1.05 * mean[0], mean
    key(c, 4.75, 0.35)


def ladder(c, x, steps, full, half, color, fill, free=()):
    """Levels at the heights `steps` with two places each; the first `full` levels hold two balls."""
    for k, y in enumerate(steps):
        c.segment((x - half, y), (x + half, y), color=color, width=1.4)
        if k < full:
            for d in (-0.24, 0.24):
                ball(c, x + d, y, 0.17, fill, width=0.6)
        elif k in free:
            c.circle((x - 0.24, y), 0.17, color=GREY, fill="white", width=0.9, dash="dashed", layer=MARK)


@figure("p10-02-two-ladders", size=(FULL, 2.7), aspect="auto", kind="energy-profile",
        alt="Three pictures with a ladder for protons and one for neutrons. Left, four steps are filled on both, and both end at the same height. In the middle, three steps with protons and five with neutrons; a blue arrow leads from the highest neutron down to a free place on the fourth step of the protons. Right, the whole ladder of the protons is lifted: five filled steps of the protons end as high as seven of the neutrons.")
def two_ladders(c):
    """P10, Chapter 2, fig:nls-two-ladders."""
    page(c, FULL, 2.7)
    h = 0.52
    low = 1.45
    steps = [low + h * k for k in range(8)]
    for x, p, n, up, free, text in ((2.1, 4, 4, 0, (), "8 protons, 8 neutrons"), (6.7, 3, 5, 0, (3,), "6 protons, 10 neutrons"), (11.3, 5, 7, 2, (), "a heavy nucleus")):
        s = [y + up * h for y in steps]
        ladder(c, x - 0.95, s[:max(p, 4) if not up else p + 1], p, 0.55, INK, True, free)
        ladder(c, x + 0.95, steps[:max(n, 4) + (1 if up else 0)], n, 0.55, INK, False)
        words(c, x - 0.95, 0.88, "protons")
        words(c, x + 0.95, 0.88, "neutrons")
        words(c, x, 0.35, text)
        top = [s[p - 1], steps[n - 1]]
        if free:
            assert top[1] > s[3]
            way(c, (x + 0.42, top[1] - 0.06), (x - 0.95 + 0.0, s[3] + 0.1), color=BETA, width=2.0, layer=LABEL)
        else:
            assert abs(top[0] - top[1]) < 1e-9
            c.segment((x - 1.7, top[0] + 0.26), (x + 1.7, top[0] + 0.26), color=GREY, width=0.8, dash="dashed")
    x = 11.3 - 0.95
    c.arrow((x - 0.1, low - 0.1), (x - 0.1, low + 2 * h - 0.12), color=RUST, width=2.0)
    words(c, x - 0.24, low + 0.4, "push", pos="left", color=RUST)
    c.arrow((0.22, 2.6), (0.22, 4.4), color=INK, width=1.1)
    words(c, 0.1, 4.75, "energy", pos="right")


@figure("p10-02-inside-a-beta-decay", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Left, a nucleus of 6 protons and 8 neutrons, carbon-14, with one marked neutron. An arrow leads to the right, to a nucleus of 7 protons and 7 neutrons, nitrogen-14: the marked ball is a proton now. A blue arrow with the letter e minus and a grey one with an antineutrino leave it.")
def inside_beta(c):
    """P10, Chapter 2, fig:nls-inside-beta."""
    page(c, FULL, 2.2)
    r, y = 0.36, 3.35
    pts, has = spread(14, 6)
    mark = min((k for k in range(14) if not has[k]), key=lambda k: math.hypot(pts[k][0] - 0.3, pts[k][1] - 0.2))
    for x, after in ((2.4, False), (7.6, True)):
        kinds = [h or (after and k == mark) for k, h in enumerate(has)]
        assert sum(kinds) == (7 if after else 6)
        for (u, v), p in zip(pts, kinds, strict=True):
            ball(c, x + 2 * r * u, y + 2 * r * v, r, p)
        u, v = pts[mark]
        c.circle((x + 2 * r * u, y + 2 * r * v), 1.18 * r, color=TEAL, width=2.8, layer=LABEL)
        words(c, x, 1.0, "nitrogen-14" if after else "carbon-14")
        words(c, x, 0.5, "7 protons, 7 neutrons" if after else "6 protons, 8 neutrons")
    way(c, (4.5, y), (5.5, y), width=2.0)
    way(c, (9.5, y + 0.6), (11.9, y + 1.35), color=BETA, width=2.0)
    words(c, 12.05, y + 1.4, r"$\mathrm{e}^-$", pos="right", color=BETA)
    way(c, (9.5, y - 0.6), (11.9, y - 1.35), color=GREY, width=1.6)
    words(c, 12.05, y - 1.4, r"$\bar\nu$", pos="right")
    words(c, 10.9, y + 0.55, "electron", pos="right", color=BETA)
    words(c, 10.6, y - 0.5, "antineutrino", pos="right")


def ground(x, points):
    """A smooth ground through its hills and hollows: between two of them half a wave of a cosine."""
    for (a, u), (b, v) in pairwise(points):
        if a <= x <= b:
            return u + (v - u) * (1 - math.cos(math.pi * (x - a) / (b - a))) / 2
    raise ValueError(x)


def on(x, r, points):
    """The middle of a ball of radius r that lies on the ground at x."""
    e = 1e-4
    s = (ground(x + e, points) - ground(x - e, points)) / 2 / e
    k = math.hypot(1, s)
    return x - r * s / k, ground(x, points) + r / k


@figure("p10-02-three-hills-and-a-valley", size=(FULL, 2.4), aspect="auto", kind="mechanism",
        alt="A hilly ground. A ball lies at the bottom of a deep valley. A second ball lies on the slope of this valley, with an arrow downwards. A third ball lies in a small hollow high up, behind a wall.")
def three_hills(c):
    """P10, Chapter 2, fig:nls-three-hills."""
    page(c, FULL, 2.4)
    hills = [(0.0, 4.6), (3.2, 1.0), (9.0, 4.5), (10.9, 3.1), (13.46, 5.6)]
    xs = np.linspace(0, W, 300)
    line = [(x, ground(x, hills)) for x in xs]
    c.path([*line, (W, 0.05), (0, 0.05)], color=None, fill=tint(GREY, 0.8), closed=True)
    c.path(line, color=INK, width=1.6)
    r = 0.33
    for x in (3.2, 6.3, 10.9):
        c.circle(on(x, r, hills), r, color=INK, fill=PROTON, width=1.2, layer=MARK)
    p = on(5.9, r + 0.45, hills)
    q = on(4.75, r + 0.4, hills)
    way(c, p, q, color=RUST, width=2.2)
    words(c, 3.2, 0.5, "at the bottom")
    words(c, 6.3, 1.9, "on a slope: it rolls", pos="right")
    words(c, 11.1, 2.55, "held by a wall")
    c.segment((9.0, 4.62), (9.0, 5.1), color=GREY, width=0.8)
    words(c, 9.0, 5.35, "wall")


@figure("p10-02-a-nucleus-takes-an-electron", size=(FULL, 2.5), aspect="auto", kind="mechanism",
        alt="Two cards. In each a cluster of balls lies at the bottom and two levels lie above it, the inner shell and an outer shell. Left, a violet arrow leads an electron from the inner shell into the nucleus. Right, a place on the inner shell is empty, an electron falls into it from the outer shell, and a wavy arrow, an X-ray, leaves.")
def capture(c):
    """P10, Chapter 2, fig:nls-capture."""
    page(c, FULL, 2.5)
    w = 6.5
    kinds = spread(7, 4)[1]
    pts = sites(7)
    for k, x in enumerate((0.1, 0.1 + w + 0.26)):
        card(c, x, 0.1, x + w, 6.25, color=PALE)
        u = x + 1.75
        has = list(kinds)
        if k:
            has[has.index(True)] = False
        for (a, b), p in zip(pts, has, strict=True):
            ball(c, u + 0.46 * a, 1.5 + 0.46 * b, 0.23, p)
        assert sum(has) == 4 - k
        for y, name in ((3.3, "inner shell"), (5.1, "outer shell")):
            c.segment((x + 0.6, y), (x + 2.9, y), color=INK, width=1.5)
            words(c, x + 3.05, y, name, pos="right")
        full = [(u - 0.45, 3.3), (u - 0.45, 5.1)] + ([] if k else [(u + 0.45, 3.3), (u + 0.45, 5.1)])
        for p in full:
            c.circle(p, 0.15, color=BETA, fill=BETA, width=0.8, layer=MARK)
        if k:
            for p in ((u + 0.45, 3.3), (u + 0.45, 5.1)):
                c.circle(p, 0.15, color=BETA, fill="white", width=1.0, dash="dashed", layer=MARK)
            way(c, (u + 0.45, 4.9), (u + 0.45, 3.52), color=BETA, width=2.0)
            wave(c, (u + 0.75, 4.2), (x + 5.5, 4.2), RUST, turns=6)
            words(c, x + 4.4, 4.62, "X-ray", color=RUST)
            words(c, x + 2.75, 1.5, "one proton fewer", pos="right")
        else:
            way(c, (u + 0.45, 3.1), (u + 0.2, 2.25), color=CAPTURE, width=2.2, layer=LABEL)
            words(c, x + 2.5, 2.6, "taken in", pos="right", color=CAPTURE)
            words(c, x + 2.75, 1.5, "one proton too many", pos="right")


@figure("p10-02-error-broken-nucleus", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="Left, an egg with a zigzag crack across it, and a red cross. Right, a whole ball on a slope above a valley, with an arrow downwards.")
def broken(c):
    """P10, Chapter 2, fig:nls-error-broken."""
    page(c, FULL, 2.0)
    t = np.linspace(0, 2 * math.pi, 120)
    x, y = 3.0, 3.0
    c.path([(x + 1.15 * math.sin(a) * (1 - 0.12 * math.cos(a)), y + 1.55 * math.cos(a)) for a in t], color=INK, fill="#F5E6D3", width=1.6, closed=True)
    zig = [(-1.13, 0.1), (-0.75, 0.42), (-0.4, -0.02), (0.0, 0.45), (0.35, 0.05), (0.75, 0.5), (1.12, 0.15)]
    c.path([(x + u, y + v) for u, v in zig], color=INK, width=1.8)
    for u, v in ((1.65, 1.0),):
        s = 0.32
        c.segment((x + u - s, y + v - s), (x + u + s, y + v + s), color=BAD, width=3.0)
        c.segment((x + u - s, y + v + s), (x + u + s, y + v - s), color=BAD, width=3.0)
    words(c, x, 0.75, "cracked: it was whole once")
    hills = [(7.0, 4.5), (11.0, 1.4), (13.3, 2.6)]
    xs = np.linspace(7.0, 13.3, 160)
    line = [(v, ground(v, hills)) for v in xs]
    c.path([*line, (13.3, 1.1), (7.0, 1.1)], color=None, fill=tint(GREY, 0.8), closed=True)
    c.path(line, color=INK, width=1.6)
    r = 0.36
    c.circle(on(8.7, r, hills), r, color=INK, fill=PROTON, width=1.2, layer=MARK)
    way(c, on(9.2, r + 0.4, hills), on(10.2, r + 0.35, hills), color=RUST, width=2.2)
    words(c, 10.1, 0.75, "whole, and on a slope")

