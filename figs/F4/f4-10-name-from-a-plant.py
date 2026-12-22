"""F4, Chapter 10, fig:rin-plants. Four plants and the names that came from them."""

import math

from chb.figlib import FULL, figure

from _f4_ring import MARK, page, tint

GREEN, BROWN, RESIN = "#4D7C0F", "#6B3F1D", "#D97706"
WORDS = (("benzoin", "a resin for incense", "benzoic acid"), ("\\textit{salix}", "Latin for willow", "salicylic acid"),
         ("thyme", "the herb", "thymol"), ("vanilla", "little pod, in Spanish", "vanillin"))


def leaf(c, p, deg, long, wide, colour=GREEN):
    """A leaf from its stalk at p."""
    u, v = (math.cos(math.radians(deg)), math.sin(math.radians(deg))), (-math.sin(math.radians(deg)), math.cos(math.radians(deg)))
    side = [(t / 12, wide * math.sin(math.pi * (t / 12) ** 0.8)) for t in range(13)]
    pts = [(p[0] + long * a * u[0] + s * b * v[0], p[1] + long * a * u[1] + s * b * v[1]) for s, row in ((1, side), (-1, side[::-1])) for a, b in row]
    c.path(pts, closed=True, fill=tint(colour, 0.55), color=colour, width=0.7)
    c.segment(p, (p[0] + 0.85 * long * u[0], p[1] + 0.85 * long * u[1]), color=colour, width=0.5)


def trunk(c, x):
    """A piece of bark with drops of resin."""
    c.path([(x - 0.55, 2.1), (x - 0.42, 3.4), (x - 0.5, 4.8), (x + 0.5, 4.8), (x + 0.4, 3.5), (x + 0.6, 2.1)], closed=True, fill=tint(BROWN, 0.6),
           color=BROWN, width=1.0)
    for dx in (-0.25, 0.0, 0.27):
        c.path([(x + dx, 2.3), (x + dx * 0.8 + 0.04, 3.3), (x + dx * 0.9, 4.6)], color=BROWN, width=0.5)
    c.segment((x - 0.3, 4.15), (x + 0.3, 4.3), color=BROWN, width=1.8)
    for dx, y, r in ((-0.12, 3.85, 0.13), (0.14, 3.6, 0.17), (-0.02, 3.2, 0.12)):
        drop = [(x + dx + r * math.sin(math.radians(t)), y - r * math.cos(math.radians(t))) for t in range(-140, 141, 10)]
        c.path([*drop, (x + dx, y + 2.1 * r)], closed=True, fill=tint(RESIN, 0.25), color=RESIN, width=0.8)


def willow(c, x):
    stem = [(x - 0.65 + 1.3 * t, 2.15 + 2.0 * t ** 0.8) for t in [k / 10 for k in range(11)]]
    c.path(stem, color=BROWN, width=1.4)
    for k in range(1, 10):
        leaf(c, stem[k], 118 if k % 2 else -12, 0.85, 0.1)
    leaf(c, stem[10], 60, 0.6, 0.1)


def thyme(c, x):
    for dx, bend, top in ((-0.35, -0.25, 4.3), (0.05, 0.05, 4.8), (0.4, 0.35, 4.2)):
        stem = [(x + dx * t + bend * t * t, 2.15 + (top - 2.15) * t) for t in [k / 8 for k in range(9)]]
        c.path(stem, color=BROWN, width=1.0)
        for p in stem[2:]:
            leaf(c, p, 28, 0.3, 0.07)
            leaf(c, p, 152, 0.3, 0.07)


def pods(c, x):
    for dx, colour in ((-0.45, 0.1), (-0.05, 0.0), (0.35, 0.2)):
        pts = [(x + dx + 0.18 * math.sin(2.2 * t), 2.2 + 2.5 * t) for t in [k / 14 for k in range(15)]]
        edge = [0.1 * math.sin(math.pi * min(1, 0.12 + 0.88 * k / 14)) + 0.015 for k in range(15)]
        c.path([*[(p[0] - e, p[1]) for p, e in zip(pts, edge, strict=True)], *[(p[0] + e, p[1]) for p, e in zip(pts[::-1], edge[::-1], strict=True)]],
               closed=True, fill=tint(BROWN, colour), color="#3F2410", width=0.8)


@figure("f4-10-name-from-a-plant", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Four small drawings with a word each. A piece of bark with drops of resin: benzoin, which gave the name benzoic acid. A branch with long "
            "narrow leaves: salix, Latin for willow, which gave salicylic acid. A herb with small leaves: thyme, which gave thymol. Three long dark "
            "pods: vanilla, little pod in Spanish, which gave vanillin.")
def name_from_a_plant(c):
    page(c, FULL, 2.05)
    for k, (draw, (word, what, name)) in enumerate(zip((trunk, willow, thyme, pods), WORDS, strict=True)):
        x = 1.68 + 3.37 * k
        draw(c, x)
        c.text((x, 1.65), rf"\strut {word}")
        c.label((x, 1.22), rf"\text{{\strut {what}}}", pos="center", color="mutedtext", size="footnotesize")
        c.arrow((x, 0.98), (x, 0.66), color="muted")
        c.text((x, 0.4), rf"\strut \textbf{{{name}}}", color=MARK)
