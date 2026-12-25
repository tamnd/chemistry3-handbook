"""I2, Chapter 11, Section 2: what goes free. fig:che-count, fig:che-box, fig:che-heat-and-freedom, fig:che-where-heat, fig:che-error-bonds,
fig:che-check-count, and the cards of fig:che-three-bars and fig:che-heat-of-ring, which have the same bars."""

from _i2 import STRUT, cross, hook, page
from _i2_11 import AMM, BAD, CADMIUM, CADMIUM_METHYL, COPPER, ENN, FREE_HUE, GOOD, HEAT_HUE, NICKEL, ZINC, heat
from _i2_11_draw import ACID, SHORE, WATER_HUE, arrow, bars, dot, en, flat, key, panel, six

from chb.figlib import FULL, figure


@figure("i2-11-count-before-and-after", size=(FULL, 2.15), aspect="auto", kind="particles",
        alt="Left: a nickel ion with six single dots, and three free bows with two dots each: four particles. Right: a nickel ion held by three "
            "bows, and six free single dots: seven particles.")
def count(c):
    page(c, FULL, 2.15)
    panel(c, 0.15, 0.9, 6.0, 5.2)
    panel(c, 7.45, 0.9, 13.3, 5.2)
    six(c, 1.95, 3.05, 1.25, "NH3")
    for x, y, a in ((4.7, 4.3, 0), (4.75, 3.05, 20), (4.65, 1.75, -15)):
        en(c, x, y, 0.45, a, r=0.2)
    arrow(c, 6.15, 7.3, 3.05)
    six(c, 9.3, 3.05, 1.25, "en")
    free = [(11.7, 4.5), (12.75, 4.05), (11.6, 3.35), (12.7, 2.75), (11.65, 2.1), (12.6, 1.55)]
    for p in free:
        dot(c, p, AMM, 0.2)
    assert len(free) == 6
    c.text((3.07, 0.45), STRUT + r"\textbf{4} particles: 1 ion, 3 en", gap=0)
    c.text((10.37, 0.45), STRUT + r"\textbf{7} particles: 1 ion, 6 ammonia", gap=0)


@figure("i2-11-box-with-free-particles", size=(FULL, 2.0), aspect="auto", kind="particles",
        alt="Two boxes with many small pale dots for water. In the left box one nickel ion with six ammonia and three en, four coloured particles. In "
            "the right box one nickel ion with three en and six ammonia, seven coloured particles, spread over the box.")
def box(c):
    import random
    page(c, FULL, 2.0)
    rng = random.Random(7)
    left = [("ion", 1.9, 3.3, 0), ("en", 4.6, 4.2, 25), ("en", 5.3, 1.9, -40), ("en", 3.4, 1.55, 10)]
    right = [("ion", 10.6, 2.4, 0)] + [("nh", x, y, 0) for x, y in ((8.0, 4.3), (8.3, 1.4), (9.0, 3.1), (12.6, 4.2), (12.8, 1.5), (11.3, 4.5))]
    assert len(left) == 4 and len(right) == 7
    for x0, things, words in ((0.15, left, "4 coloured particles"), (7.05, right, "7 coloured particles")):
        panel(c, x0, 0.8, x0 + 6.25, 4.95)
        placed = []
        for _ in range(6000):
            p = (rng.uniform(x0 + 0.2, x0 + 6.05), rng.uniform(1.0, 4.75))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.09 for q in placed) and all(
                    (p[0] - x) ** 2 + (p[1] - y) ** 2 > {"ion": 1.05, "en": 0.62, "nh": 0.12}[k] ** (2 if k != "nh" else 1) for k, x, y, _ in things):
                placed.append(p)
        for p in placed[:110]:
            c.circle(p, 0.05, fill="#CBD5E1", color=None)
        for k, x, y, a in things:
            if k == "ion":
                six(c, x, y, 0.72, "NH3" if x0 < 1 else "en")
            elif k == "en":
                en(c, x, y, 0.3, a, r=0.13)
            else:
                dot(c, (x, y), AMM, 0.14)
        c.text((x0 + 3.1, 0.4), STRUT + words, gap=0)


FIVE = (("nickel(II)", r"6 ammonia, 3 en", NICKEL), ("copper(II)", "4 ammonia, 2 en", COPPER), ("zinc(II)", "4 ammonia, 2 en", ZINC),
        ("cadmium(II)", "4 ammonia, 2 en", CADMIUM), ("cadmium(II)", "4 methylamine, 2 en", CADMIUM_METHYL))


def zero(c, x, low, high, left, right):
    c.segment((x, low), (x, high), color="ink", width=1.1)
    c.text((x + 0.15, high + 0.25), STRUT + right, pos="right", gap=0, color="mutedtext")
    c.text((x - 0.15, high + 0.25), STRUT + left, pos="left", gap=0, color="mutedtext")


@figure("i2-11-heat-and-freedom-of-the-gain", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Five exchanges with two bars each, in kJ/mol. Nickel: heat 29.2, freedom 21.4. Copper: heat 13.3, freedom 28.0. Zinc: heat 6.8 against, "
            "freedom 19.5. Cadmium: heat 6.5, freedom 8.4. Cadmium against methylamine: heat 3.0 against, freedom 22.1.")
def split_bars(c):
    page(c, FULL, 3.0)
    x0, scale = 7.3, 0.155
    zero(c, x0, 0.55, 6.6, "works against it", "helps the chelate")
    for k, (metal, words, (_, whole, h, free)) in enumerate(FIVE):
        y = 6.0 - 1.2 * k
        c.text((0.2, y + 0.2), STRUT + metal, pos="right", gap=0)
        c.text((0.2, y - 0.28), STRUT + words, pos="right", gap=0, color="mutedtext")
        bars(c, x0, scale, y, -h, -free)
        assert free < 0
        c.label((13.2, y), f"{-whole:.1f}", pos="left", gap=0)
    c.text((13.25, 7.3), STRUT + "whole gain", pos="left", gap=0)
    key(c, 0.2, 7.3, 1.9)
    c.text((13.25, 0.2), STRUT + "kJ/mol", pos="left", gap=0, color="mutedtext")


@figure("i2-11-where-the-heat-comes-from", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three rows. Carbon at the nitrogen: methylamine gives off 9.5 kJ/mol more than ammonia, for four of them on cadmium. Two hands pushed "
            "together: the chain already holds them, no number found. Water that must leave the hands: no number found.")
def where_heat(c):
    page(c, FULL, 2.6)
    more = heat("Cd2+", "NH3", 4, "llnl") - heat("Cd2+", "CH3NH2", 4)
    assert abs(more - 9.5) < 0.05
    rows = (("a carbon atom at the nitrogen", "A nitrogen with a carbon beside it can hold better.", "9.5 kJ/mol for four, on cadmium", GOOD),
            ("hands that push each other", "Two ammonia side by side repel each other. In en the chain has them close already.", "we found no number", SHORE),
            ("water at the free hands", "Before a hand can hold, the water on it must go.", "we found no number", SHORE))
    for k, (head, words, number, hue) in enumerate(rows):
        y = 6.45 - 2.15 * k
        panel(c, 0.15, y - 1.95, 13.3, y, hue=hue)
        x, m = 1.3, y - 0.97
        if k == 0:
            c.segment((x - 0.5, m), (x + 0.45, m), color="ink", width=1.6)
            c.circle((x - 0.5, m), 0.3, fill="#334155", color="#334155")
            c.label((x - 0.5, m), r"\mathrm{C}", pos="center", color="white", size="footnotesize", tick=True)
            c.circle((x + 0.45, m), 0.3, fill=ENN, color=ENN)
            c.label((x + 0.45, m), r"\mathrm{N}", pos="center", color="white", size="footnotesize", tick=True)
        elif k == 1:
            for s in (-1, 1):
                dot(c, (x + 0.3 * s, m), AMM, 0.22)
                c.arrow((x + 0.6 * s, m), (x + 1.0 * s, m), color=BAD, width=1.3)
        else:
            dot(c, (x, m), ENN, 0.24)
            for u, v in ((-0.6, 0.25), (0.55, 0.4), (0.2, -0.6), (-0.55, -0.4)):
                dot(c, (x + u, m + v), WATER_HUE, 0.13, True)
        c.text((2.7, y - 0.45), STRUT + rf"\textbf{{{head}}}", pos="right", gap=0)
        c.text((2.7, y - 0.98), STRUT + words, pos="right", gap=0)
        c.text((2.7, y - 1.5), STRUT + number, pos="right", gap=0, color=GOOD if k == 0 else "mutedtext")


@figure("i2-11-error-stronger-bonds", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="With a cross: the chelate is more stable because its bonds are stronger. With a hook: the bonds are as long, 212.6 and 213.2 pm. More "
            "particles go free, and for some metals more heat.")
def error(c):
    page(c, FULL, 1.3)
    panel(c, 0.15, 1.75, 13.3, 3.15, fill="#FFF1F2", hue=BAD)
    panel(c, 0.15, 0.15, 13.3, 1.55, fill="#F0FDF4", hue=GOOD)
    cross(c, 0.65, 2.45, 0.18)
    hook(c, 0.65, 0.88)
    c.text((1.2, 2.45), STRUT + "The chelate is more stable because its bonds are stronger.", pos="right", gap=0)
    c.text((1.2, 1.15), STRUT + "The bonds are as long as the others, 213.2 and 212.6 pm.", pos="right", gap=0)
    c.text((1.2, 0.6), STRUT + "More particles go free, and with some metals more heat is given off.", pos="right", gap=0)


def claw(c, x, y, s, free=True):
    """EDTA as a chain with six hands: two of nitrogen in the middle, four acid groups at the ends."""
    n1, n2 = (x - 0.4 * s, y), (x + 0.4 * s, y)
    c.segment(n1, n2, color=ENN, width=1.8)
    ends = [(x - 1.1 * s, y + 0.55 * s), (x - 1.1 * s, y - 0.55 * s), (x + 1.1 * s, y + 0.55 * s), (x + 1.1 * s, y - 0.55 * s)]
    for k, p in enumerate(ends):
        c.segment(n1 if k < 2 else n2, p, color=ENN, width=1.8)
        dot(c, p, ACID, 0.17 * s)
    dot(c, n1, ENN, 0.17 * s)
    dot(c, n2, ENN, 0.17 * s)


@figure("i2-11-check-count-the-free", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Left: a calcium ion with six water molecules and one EDTA with six hands. Right: a calcium ion held by all six hands of EDTA, and an empty "
            "box with a question mark for the water.")
def check(c):
    page(c, FULL, 1.9)
    panel(c, 0.15, 0.75, 6.3, 4.65)
    panel(c, 7.55, 0.75, 13.3, 4.65)
    six(c, 1.75, 2.7, 1.15, "H2O", word="Ca")
    claw(c, 4.7, 2.7, 1.0)
    arrow(c, 6.4, 7.45, 2.7)
    flat(c, 9.2, 2.7, 1.15, [ENN, ACID, ACID, ENN, ACID, ACID], chains=[(0, 1, ENN), (0, 5, ENN), (3, 2, ENN), (3, 4, ENN)], word="Ca", bulge=0.6)
    c.rounded_rect(11.0, 1.5, 12.9, 3.9, 0.12, fill="white", color="mutedtext", width=1.0, dash="dashed")
    c.label((11.95, 2.95), r"\mathbf{?}", pos="center", gap=0)
    c.text((11.95, 2.05), STRUT + "water", gap=0, color=WATER_HUE)
    c.text((3.2, 0.35), STRUT + "before", gap=0, color="mutedtext")
    c.text((10.4, 0.35), STRUT + "after", gap=0, color="mutedtext")


@figure("i2-11-problem-three-bars", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Three pairs of bars in kJ/mol. S: heat 3.0 against, freedom 22.1. T: heat 29.2, freedom 21.4. U: heat 58.6, freedom 19.8 against.")
def three_bars(c):
    page(c, FULL, 2.1)
    x0, scale = 4.6, 0.115
    zero(c, x0, 0.75, 4.45, "works against it", "helps the ring or rings")
    ring = (None, -5.708 * 6.8, -14 * 4.184, -5.708 * 6.8 + 14 * 4.184)
    assert abs(ring[3] - 19.8) < 0.05 and abs(ring[2] + 58.6) < 0.05
    for k, (name, (_, _, h, free)) in enumerate((("S", CADMIUM_METHYL), ("T", NICKEL), ("U", ring))):
        y = 3.85 - 1.2 * k
        c.text((0.5, y), STRUT + rf"\textbf{{{name}}}", gap=0)
        bars(c, x0, scale, y, -h, -free)
    key(c, 9.0, 0.3, 1.9)
    c.text((13.25, 0.3), STRUT + "kJ/mol", pos="left", gap=0, color="mutedtext")


@figure("i2-11-heat-of-the-ring", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Two pairs of bars in kJ/mol for the step from an open chain to a ring with the same four nitrogen atoms. Nickel: heat 59 helps, freedom 14.5 "
            "works against it. Copper: heat 14 works against it, freedom 40 helps.")
def ring_bars(c):
    page(c, FULL, 1.75)
    x0, scale = 5.6, 0.105
    zero(c, x0, 0.65, 3.55, "works against it", "helps the ring")
    for k, (name, h, free) in enumerate((("nickel(II)", 130 - 71, 2.5 - 17), ("copper(II)", 77 - 91, 64 - 24))):
        y = 2.95 - 1.3 * k
        c.text((0.2, y), STRUT + name, pos="right", gap=0)
        bars(c, x0, scale, y, h, free)
    key(c, 9.0, 0.3, 1.9)
    c.text((13.25, 0.3), STRUT + "kJ/mol", pos="left", gap=0, color="mutedtext")
    assert HEAT_HUE != FREE_HUE
