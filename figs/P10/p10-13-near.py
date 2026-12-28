"""P10, Chapter 13: a cage, a chain and an address, the short ways of electrons and alpha particles in tissue, and two ways of loss at the same time."""

from _p10_pet import (ALPHA, BACK, BETA, CAPTURE, DARK, FILL, FULL, GAMMA, GREY, INK, LABEL, LUTETIUM, MARK, MOTHER, PALE, SHINE, Plot, W, body, bold, card, ellipse, figure,
                      left, lines, math, np, page, rect, says, spot, tint, wave, words)

WALL = "#B45309"


def cage(c, x, y, r=0.8, color=MOTHER):
    """A metal ion with eight arms round it."""
    c.circle((x, y), r, color=INK, fill=tint(color, 0.88), width=1.3, layer=FILL)
    for k in range(8):
        a = math.pi * (k + 0.5) / 4
        p = (x + 0.72 * r * math.cos(a), y + 0.72 * r * math.sin(a))
        c.segment((x, y), p, color=GREY, width=1.0, dash="dashed", layer=FILL)
        c.circle(p, 0.12 * r, color=INK, fill="#1D4ED8" if k % 2 else "#DC2626", width=0.7, layer=MARK)
    c.circle((x, y), 0.3 * r, color=INK, fill=color, width=0.8, layer=MARK)


def chain(c, x0, x1, y, n=5, size=0.14):
    """A flexible link as a zigzag."""
    xs = np.linspace(x0, x1, 2 * n + 1)
    c.path([(u, y + (size if k % 2 else -size) * (0 < k < 2 * n)) for k, u in enumerate(xs)], color=INK, width=1.6)


def key(c, x, y, s=0.4, color=CAPTURE):
    """The part that fits: a triangle that points to the right."""
    c.polygon([(x, y - s), (x + 1.3 * s, y), (x, y + s)], color=INK, fill=tint(color, 0.35), width=1.0, layer=MARK)


def lock(c, x, y, s=0.4, color=CAPTURE):
    """A protein in the wall of a cell with a notch to the left into which the key fits."""
    c.polygon([(x, y - 1.7 * s), (x + 2.2 * s, y - 1.7 * s), (x + 2.2 * s, y + 1.7 * s), (x, y + 1.7 * s), (x, y + s), (x + 1.3 * s, y), (x, y - s)],
              color=INK, fill=tint(color, 0.75), width=1.0, layer=MARK)


@figure("p10-13-cage-chain-address", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A molecule in three parts. Left a cage whose eight arms hold a metal ion. In the middle a chain. Right a part in the form of a triangle that fits into a notch of a protein in the wall of a cell.")
def cage_chain(c):
    """P10, Chapter 13, fig:pet-cage-chain-address."""
    page(c, FULL, 2.2)
    y = 3.35
    cage(c, 1.9, y, 1.15)
    chain(c, 3.05, 6.6, y)
    key(c, 6.6, y, 0.5)
    ellipse(c, 13.0, y, 3.0, 2.2, color=WALL, fill=tint(WALL, 0.92), width=2.6, layer=BACK)
    lock(c, 9.4, y, 0.5)
    c.arrow((7.6, y), (9.2, y), color=GREY, width=1.2)
    for x, head, a in ((1.9, "a cage", "holds the metal"), (4.8, "a chain", "keeps them apart"), (7.6, "an address", "fits one protein")):
        bold(c, x, 1.55, head)
        words(c, x, 1.08, a, color=GREY)
    words(c, 9.4, 4.6, "protein", color=CAPTURE)
    lines(c, 11.25, 3.6, ("a cell of", "the tumour"))
    says(c, "drawn, not to scale")


@figure("p10-13-short-way-in-tissue", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="A scale from 0 to 4 millimetres of tissue with a row of small cells below it. Alpha particles go 0.04 to 0.1 millimetres. The electrons of lutetium-177 go 0.28 millimetres in the mean and at most 1.8. Those of yttrium-90 go 3.6 millimetres in the mean. An arrow for photons of 511 kiloelectronvolts leaves the picture.")
def short_way(c):
    """P10, Chapter 13, fig:pet-short-way-in-tissue."""
    page(c, FULL, 2.75)
    p = Plot(c, (3.4, 1.85, 12.6, 6.3), (0, 4), (0, 4))
    p.axes((0, 1, 2, 3, 4), (), "way in tissue, mm", "")
    for v in (1, 2, 3, 4):
        p.upright(v, 0, 4, color=PALE, width=0.7, dash="solid")
    size = p.at(0.03, 0)[0] - 3.4
    for k in range(int(9.2 / size)):
        c.circle((3.4 + size * (k + 0.5), 1.85 + 0.6 * size), size / 2, color=WALL, fill=tint(WALL, 0.8), width=0.35, layer=FILL)
    words(c, 3.2, 2.1, "a row of cells", pos="left", color=WALL)
    rows = ((3.45, ALPHA, r"$\alpha$", None), (2.6, BETA, r"$\beta^{-}$ of $^{177}$Lu", (0.28, 1.8)), (1.75, BETA, r"$\beta^{-}$ of $^{90}$Y", (3.6, None)),
            (0.95, GAMMA, r"$\gamma$ of 511 keV", None))
    for y, col, name, ends in rows:
        v = p.at(0, y)[1]
        words(c, 3.2, v, name, pos="left", color=col)
        if col == ALPHA:
            c.segment(p.at(0, y), p.at(0.1, y), color=col, width=4.5)
            p.text(0.2, y, "0.04 to 0.1 mm, one to three cells", color=col, pos="right")
        elif ends:
            c.segment(p.at(0, y), p.at(ends[0], y), color=col, width=4.5)
            if ends[1]:
                c.segment(p.at(ends[0], y), p.at(ends[1], y), color=col, width=1.2)
                c.segment((p.at(ends[1], y)[0], v - 0.13), (p.at(ends[1], y)[0], v + 0.13), color=col, width=1.6)
                p.text(1.9, y, "mean 0.28 mm, at most 1.8 mm", color=col, pos="right")
            else:
                p.text(1.9, y + 0.33, "mean 3.6 mm", color=col, pos="right")
        else:
            wave(c, p.at(0, y), (12.9, v), color=col)
            p.text(1.9, y + 0.33, "half of them pass 72 mm", color=col, pos="right")
    says(c, "drawn to scale")


@figure("p10-13-many-hits-from-around", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A lump of about three hundred small cells. Seven of ten carry the address. Sixty blue ways of electrons start in these, and each crosses fourteen cells. A cell without the address, drawn in red, is crossed by four of them.")
def many_hits(c):
    """P10, Chapter 13, fig:pet-many-hits."""
    page(c, FULL, 3.0)
    rng = np.random.default_rng(11)
    d, x0, y0 = 0.3, 4.1, 3.95                       # a cell of 0.02 mm is 0.3 cm wide, so 0.28 mm are 4.2 cm
    spots = [(x0 + d * (i + 0.5 * (j % 2)), y0 + d * 0.866 * j) for j in range(-12, 13) for i in range(-12, 13)]
    spots = [s for s in spots if math.hypot(s[0] - x0, s[1] - y0) < 2.75]
    mark = {k for k in range(len(spots)) if rng.random() < 0.7}
    ways = []
    for k in rng.choice(sorted(mark), 60, replace=False):
        a = rng.uniform(0, 2 * math.pi)
        ways.append((np.array(spots[k]), np.array([math.cos(a), math.sin(a)])))

    def hit(k):
        n = 0
        for p, u in ways:
            s = (np.array(spots[k]) - p) @ u
            n += 0 < s < 14 * d and np.linalg.norm(p + s * u - np.array(spots[k])) < 0.45 * d
        return n

    mid = max((k for k in range(len(spots)) if k not in mark), key=hit)
    assert hit(mid) == 4, hit(mid)
    for k, s in enumerate(spots):
        c.circle(s, 0.47 * d, color="#9CA3AF", fill=tint(CAPTURE, 0.72) if k in mark else "white", width=0.5, layer=FILL)
    c.circle(spots[mid], 0.47 * d, color="#BE123C", fill="#FDA4AF", width=1.8, layer=LABEL)
    for p, u in ways:
        q = p + 14 * d * u
        end = min(1.0, next((v for v in np.linspace(0, 1, 300) if not (0.15 < (p + v * (q - p))[0] < 7.9 and 0.4 < (p + v * (q - p))[1] < 7.4)), 1.0))
        c.segment(tuple(p), tuple(p + end * (q - p)), color=BETA, width=0.6, layer=MARK)
        c.circle(tuple(p), 0.09, color=INK, fill=MOTHER, width=0.5, layer=MARK)
    y = 6.4
    c.circle((8.5, y), 0.2, color="#9CA3AF", fill=tint(CAPTURE, 0.72), layer=MARK)
    words(c, 8.9, y, "cell with the address", pos="right")
    c.circle((8.5, y - 0.7), 0.2, color="#9CA3AF", fill="white", layer=MARK)
    words(c, 8.9, y - 0.7, "cell without it", pos="right")
    c.circle((8.5, y - 1.4), 0.12, color=INK, fill=MOTHER, layer=MARK)
    words(c, 8.9, y - 1.4, r"an atom of $^{177}$Lu decays", pos="right")
    c.segment((8.25, y - 2.1), (8.75, y - 2.1), color=BETA, width=1.6)
    words(c, 8.9, y - 2.1, "way of its electron", pos="right")
    c.circle((8.5, y - 2.8), 0.2, color="#BE123C", fill="#FDA4AF", width=1.8, layer=MARK)
    lines(c, 8.9, y - 2.8, ("has no address, and", "four electrons hit it"))
    c.segment((8.3, 1.55), (8.3 + 5 * d, 1.55), color=INK, width=1.6)
    words(c, 10.0, 1.55, "0.1 mm", pos="right")
    says(c, "simulated")


@figure("p10-13-same-address-two-tasks", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two cards. Left: the molecule carries gallium-68, and two photons leave the body for a picture. Right: the same molecule carries lutetium-177, whose electrons stop in the cells around, and only a few photons get out.")
def two_tasks(c):
    """P10, Chapter 13, fig:pet-two-tasks."""
    page(c, FULL, 2.75)
    for j, (head, sub) in enumerate(((r"$^{68}$Ga shows", "half-life 68 minutes"), (r"$^{177}$Lu treats", "half-life 6.6 days"))):
        x = 0.1 + 6.7 * j
        card(c, x, 0.7, x + 6.45, 6.85, color=PALE)
        bold(c, x + 0.35, 6.4, head, pos="right")
        words(c, x + 6.15, 6.4, sub, pos="left", color=GREY)
        ellipse(c, x + 4.75, 3.7, 1.2, 1.9, color=WALL, fill=tint(WALL, 0.92), width=2.0, layer=BACK)
        lock(c, x + 3.35, 3.7, 0.32)
        key(c, x + 3.35, 3.7, 0.32)
        chain(c, x + 2.2, x + 3.35, 3.7, 3, 0.1)
        cage(c, x + 1.6, 3.7, 0.6, color=CAPTURE if j == 0 else MOTHER)
        if j == 0:
            u = np.array([math.cos(1.25), math.sin(1.25)])
            m = np.array([x + 1.6, 3.7])
            wave(c, tuple(m + 0.75 * u), tuple(m + 2.35 * u))
            wave(c, tuple(m - 0.75 * u), tuple(m - 2.35 * u))
            words(c, x + 2.75, 5.6, "out of the body", color=GAMMA, pos="right")
            words(c, x + 3.2, 1.1, "two photons: a picture")
        else:
            m = (x + 1.6, 3.7)
            for a, r in ((0.35, 2.3), (0.75, 2.2), (-0.45, 2.6), (-0.15, 3.6), (2.4, 1.3), (-2.2, 1.6), (-1.35, 1.7), (1.5, 1.6)):
                p = (m[0] + 0.7 * math.cos(a), m[1] + 0.7 * math.sin(a))
                q = (m[0] + (0.7 + r * 0.8) * math.cos(a), m[1] + (0.7 + r * 0.8) * math.sin(a))
                c.segment(p, q, color=BETA, width=1.3, layer=LABEL)
                c.circle(q, 0.055, color=BETA, fill=BETA, layer=LABEL)
            words(c, x + 3.2, 1.1, r"electrons: they stay near")
    says(c, "drawn, not to scale")


@figure("p10-13-where-it-leaves", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Three falling curves over fourteen days. Decay alone leaves 48 percent after 7 days. The body alone, with a half-time of 3.5 days, leaves 25 percent. Both together leave 12 percent, with a half-time of 2.3 days.")
def where_it_leaves(c):
    """P10, Chapter 13, fig:pet-where-it-leaves."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.45, 9.4, 6.55), (0, 14), (0, 100))
    p.axes((0, 2, 4, 6, 8, 10, 12, 14), (0, 25, 50, 75, 100), "days", "left in the kidneys, percent")
    both = 55 / 24
    out = 1 / (1 / both - 1 / LUTETIUM)
    assert round(out, 1) == 3.5 and round(both, 1) == 2.3
    p.level(50, color=GREY, width=0.8)
    for h, col, w in ((LUTETIUM, MOTHER, 1.5), (out, SHINE, 1.5), (both, INK, 2.4)):
        p.curve(lambda t, h=h: 100 * left(t, h), color=col, width=w)
        p.squares([h], [50], color=col)
    ends = [100 * float(left(7, h)) for h in (LUTETIUM, out, both)]
    assert [round(v) for v in ends] == [48, 25, 12], ends
    lines(c, 9.7, 5.9, ("decay: 6.6 days",), color=MOTHER)
    lines(c, 9.7, 5.2, ("body: 3.5 days",), color="#B45309")
    lines(c, 9.7, 4.5, ("both: 2.3 days",))
    lines(c, 9.7, 3.5, ("The squares mark", "the three half-times."), color=GREY)
    says(c, "computed")


@figure("p10-13-check-which-ray-for-what", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three nuclides on the left: X sends out photons only, with a half-life of 6 hours. Y sends out electrons that go 0.3 millimetres, with 7 days. Z sends out alpha particles that go 0.05 millimetres, with 11 days. Three tasks on the right: single cells in the blood, a lump of 3 millimetres, a picture of a bone.")
def which_ray(c):
    """P10, Chapter 13, fig:pet-which-ray."""
    page(c, FULL, 2.2)
    left_ = (("X", GAMMA, r"$\gamma$ only, 6 hours"), ("Y", BETA, r"$\beta^{-}$, goes 0.3 mm, 7 days"), ("Z", ALPHA, r"$\alpha$, goes 0.05 mm, 11 days"))
    right = (("1", "cells on their own in the blood"), ("2", "a lump of 3 mm"), ("3", "a picture of the bones"))
    for k in range(3):
        y = 4.55 - 1.55 * k
        tag, col, text = left_[k]
        card(c, 0.15, y - 0.55, 6.1, y + 0.55, color=col, width=1.3)
        bold(c, 0.65, y, tag, color=col)
        words(c, 1.2, y, text, pos="right")
        tag, text = right[k]
        card(c, 7.0, y - 0.55, 13.3, y + 0.55, color=GREY)
        bold(c, 7.5, y, tag)
        words(c, 8.05, y, text, pos="right")
    says(c, "invented")
