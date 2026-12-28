"""E4, Chapter 11, Section 5: the sea and the mean river, the time that a substance stays, and the ways out of the sea."""

from _e4_gwt import (
    BACK,
    BAD,
    BROWN,
    CLAY,
    FULL,
    GREY,
    INK,
    MARK,
    NAMES,
    OLD,
    PALE,
    RIVER,
    SEA,
    WATER,
    Plot,
    W,
    card,
    figure,
    head,
    lines,
    math,
    page,
    rect,
    ring,
    stay,
    ten,
    tint,
    waves,
    way,
    words,
)

ORDER = ["HCO3", "Ca", "SiO2", "SO4", "Cl", "Na", "Mg", "K"]
PART = {name: {s: 100 * w[s] / sum(w[k] for k in ORDER) for s in ORDER} for name, w in (("river", RIVER), ("sea", SEA))}
assert [round(PART["river"][s], 1) for s in ORDER] == [52.2, 13.5, 10.4, 8.3, 5.8, 5.2, 3.4, 1.3]
assert [round(PART["sea"][s], 1) for s in ORDER] == [0.4, 1.2, 0.0, 7.8, 55.1, 30.4, 3.9, 1.1]


def share(v):
    return f"{v:.1f}" if v >= 0.1 else f"{v:.2f}"


@figure("e4-11-sea-is-no-thick-river", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Bars for eight substances, one for the mean river and one for the sea, in grams out of 100 grams of dissolved matter. River: hydrogencarbonate 52.2, calcium 13.5, silica 10.4, sulfate 8.3, chloride 5.8, sodium 5.2, magnesium 3.4, potassium 1.3. Sea: chloride 55.1, sodium 30.4, sulfate 7.8, magnesium 3.9, calcium 1.2, potassium 1.1, hydrogencarbonate 0.4, silica 0.02.")
def sea_river(c):
    """E4, Chapter 11, fig:gwt-sea."""
    page(c, FULL, 3.2)
    p = Plot(c, (3.9, 1.25, 12.6, 7.35), (0, 60), (0, 8))
    for k, s in enumerate(ORDER):
        y = 7.5 - k
        words(c, 3.7, p.at(0, y)[1], NAMES[s], pos="left")
        for name, dy, color, fill in (("river", 0.19, WATER, tint(WATER, 0.65)), ("sea", -0.19, WATER, WATER)):
            v = PART[name][s]
            (u0, v0), (u1, v1) = p.at(0, y + dy - 0.17), p.at(v, y + dy + 0.17)
            rect(c, u0, v0, max(u1, u0 + 0.02), v1, color=color, fill=fill, width=0.6)
            words(c, u1 + 0.12, (v0 + v1) / 2, share(v), pos="right", size="footnotesize")
    p.axes((0, 10, 20, 30, 40, 50, 60), (), "grams in 100 g of dissolved matter", bottom=True)
    for y, fill, name in ((3.05, tint(WATER, 0.65), "the mean river"), (2.45, WATER, "the sea")):
        rect(c, 9.7, y - 0.15, 10.1, y + 0.15, color=WATER, fill=fill, width=0.6)
        words(c, 10.3, y, name, pos="right")


OPEN = {"Na": "Na", "Mg": "Mg", "K": "K", "Ca": "Ca", "SiO2": "Si"}


@figure("e4-11-times-in-the-sea", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Residence times on a scale of powers of ten from a thousand to a thousand million years. Filled points: chloride 120 million, sodium 76 million, magnesium 15 million, sulfate 12 million, potassium 11 million, calcium 1.1 million, hydrogencarbonate 100,000, silica 23,000 years. Open rings of 1963: sodium 260 million, magnesium 45 million, potassium 11 million, calcium 8 million, silicon 8,000 years.")
def times(c):
    """E4, Chapter 11, fig:gwt-times."""
    page(c, FULL, 3.0)
    p = Plot(c, (3.9, 1.3, 12.9, 6.75), (3, 9), (0, 8))
    order = sorted(NAMES, key=lambda s: -stay(s))
    for k in range(4, 10):
        p.line((k, 0), (k, 8 if k > 5 else 6.3), color=PALE, width=0.6)
    for k, s in enumerate(order):
        y = 7.5 - k
        words(c, 3.7, p.at(0, y)[1], NAMES[s], pos="left")
        x = math.log10(stay(s))
        if s in OPEN:
            q = math.log10(OLD[OPEN[s]])
            if abs(q - x) > 0.05:
                p.line((x, y), (q, y), color=GREY, width=0.8)
            ring(c, p.at(q, y), BROWN, r=0.13)
        c.circle(p.at(x, y), 0.08 if s == "K" else 0.11, color=WATER, fill=WATER, layer=MARK)
    p.axes((3, 4, 5, 6, 7, 8, 9), (), "residence time in the sea, years", fx=ten)
    u, v = 4.5, 6.3
    c.circle((u, v), 0.11, color=WATER, fill=WATER, layer=MARK)
    words(c, u + 0.25, v, "sea and rivers divided", pos="right")
    ring(c, (u, v - 0.55), BROWN, r=0.13)
    words(c, u + 0.25, v - 0.55, "table of 1963", pos="right")


@figure("e4-11-sodium-in-sodium-out", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A cut through the sea. A river brings sodium in from the left. Three arrows lead out: into beds of salt in a bay that dries, into water that is buried in mud, and into hot basalt at the bottom.")
def sodium(c):
    """E4, Chapter 11, fig:gwt-sodium."""
    page(c, FULL, 2.8)
    y = 5.2
    ground = [(0.2, 0.3), (0.2, 6.0), (1.6, 5.75), (3.0, 5.1), (4.2, 3.1), (5.6, 2.2), (8.4, 2.0), (9.6, 3.0), (10.3, 4.55), (10.6, 4.95), (12.9, 4.95), (12.9, 5.3), (13.26, 5.55), (13.26, 0.3)]
    c.polygon(ground, fill=tint(BROWN, 0.80), color=None, layer=BACK)
    c.polygon([(2.8, y), (3.0, 5.1), (4.2, 3.1), (5.6, 2.2), (8.4, 2.0), (9.6, 3.0), (10.3, 4.55), (10.6, 4.95), (12.9, 4.95), (12.9, y)], fill=tint(WATER, 0.70), color=None, layer=BACK)
    c.path(ground[1:-1], color=INK, width=1.2)
    waves(c, 2.8, 12.9, y)
    c.polygon([(0.2, 6.0), (1.6, 5.75), (2.8, y), (2.95, y), (1.7, 5.95), (0.2, 6.2)], fill=WATER, color=WATER, width=0.8)
    c.polygon([(4.3, 3.0), (5.6, 2.2), (6.7, 2.1), (6.7, 1.75), (5.4, 1.85), (4.1, 2.75)], fill=tint(CLAY, 0.45), color=CLAY, width=0.8)
    c.polygon([(7.4, 2.05), (8.4, 2.0), (9.6, 3.0), (9.6, 1.0), (7.4, 1.0)], fill=tint("#1F2328", 0.45), color=INK, width=0.8)
    c.polygon([(10.7, 4.95), (12.9, 4.95), (12.9, 4.65), (10.9, 4.65)], fill="white", color=GREY, width=0.9)
    way(c, (0.7, 6.55), (3.3, 5.6), color=WATER, width=3.0)
    words(c, 1.5, 6.75, "sodium comes in by the rivers", pos="right", color=WATER)
    for a, b in (((6.0, 3.3), (5.55, 2.05)), ((7.6, 3.3), (8.3, 1.75)), ((9.4, 4.85), (11.6, 4.8))):
        way(c, a, b, color=BAD, width=2.2)
    words(c, 6.8, 4.1, "sodium in the sea")
    lines(c, 11.9, 4.2, ["beds of salt", "in a dry bay"], pos="center")
    lines(c, 4.75, 1.35, ["water that is", "buried in mud"], pos="center")
    lines(c, 11.2, 1.75, ["hot basalt", "under the sea"], pos="center")
    c.segment((10.1, 1.65), (9.65, 1.65), color=GREY, width=0.8)
    words(c, W - 0.2, 6.85, "drawn, not to scale", pos="left", color=GREY)


SAYS = ("The sea is 76 million years old.", "A sodium ion stays 76 million years, as a mean.", ("Without rivers the sea would lose most of its", "sodium in some hundred million years."), ("The sodium of the sea has not changed", "for 76 million years."))
assert round(stay("Na") / 1e6) in (75, 76)


@figure("e4-11-check-what-the-time-means", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four sentences with numbers. One: the sea is 76 million years old. Two: a sodium ion stays 76 million years, as a mean. Three: without rivers the sea would lose most of its sodium in some hundred million years. Four: the sodium of the sea has not changed for 76 million years.")
def meaning(c):
    """E4, Chapter 11, fig:gwt-check-time."""
    page(c, FULL, 2.4)
    y = 5.75
    for k, text in enumerate(SAYS):
        rows = [text] if isinstance(text, str) else list(text)
        h = 1.0 if len(rows) == 1 else 1.42
        card(c, 0.2, y - h, W - 0.2, y, color=PALE, width=1.2)
        head(c, 0.8, y - h / 2, k + 1)
        lines(c, 1.4, y - h / 2 + 0.25 * (len(rows) - 1), rows, step=0.5)
        y -= h + 0.2


