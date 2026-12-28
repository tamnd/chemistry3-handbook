"""T4, Chapter 1, Section 1. Six substances of tar on the scale of boiling points, and the fractions of 100 tons (gardner1915, page 47)."""

from _t4_01 import FULL, GREY, MASS, TAR, figure, page, rect, says, tint, words

COLOURS = "real"
H = 2.95
BOIL = [("benzene", 80.1), ("toluene", 110.6), ("phenol", 181.7), ("aniline", 184.1), ("naphthalene", 218.0), ("anthracene", 341.3)]
CUT = [("naphtha", 3.0, "#F3E3B0"), ("light oils and carbolic acid", 1.5, "#E3B341"), ("heavy oils", 35.0, "#9A6B2F"), ("pitch", 50.0, TAR), ("water, gas and loss", 10.5, "#ffffff")]
assert sum(m for _, m, _ in CUT) == 100


@figure("t4-01-tar-sorted-by-heat", size=(FULL, H), kind="drawing",
        alt="Above, a scale of boiling points from 0 to 400 degrees Celsius with benzene at 80.1, toluene at 110.6, phenol at 181.7, aniline at 184.1, naphthalene at 218.0 and anthracene at 341.3. Below, a bar of 100 tons of tar in five pieces: naphtha 3.0, light oils and carbolic acid 1.5, heavy oils 35.0, pitch 50.0, water, gas and loss 10.5.")
def way(c):
    page(c, FULL, H)
    at = lambda t: 0.5 + 12.2 * t / 400
    c.path([(0.5, 4.6), (13.1, 4.6)], arrow="->", width=1.1)
    for t in range(0, 401, 100):
        c.segment((at(t), 4.5), (at(t), 4.6), width=0.9)
        words(c, at(t), 4.22, f"{t} °C")
    high = {"benzene": (5.35, 0), "toluene": (6.2, 0), "phenol": (5.35, -0.6), "aniline": (6.2, 0), "naphthalene": (5.35, 0.7), "anthracene": (5.35, 0)}
    for name, t in BOIL:
        y, dx = high[name]
        c.path([(at(t), 4.6), (at(t), y - 0.45 if dx == 0 else 4.75), (at(t) + dx, y - 0.45)], color=MASS, width=1.0)
        c.circle((at(t), 4.6), 0.09, color="ink", width=0.8, fill=MASS)
        words(c, at(t) + dx, y, [name, f"{t:.1f}"])
    x, k = 0.5, 0.122
    for name, m, colour in CUT:
        rect(c, x, 1.55, x + m * k, 2.6, width=0.9, fill=colour)
        mid = x + m * k / 2
        if m >= 30:
            words(c, mid, 2.08, [name, f"{m:g} tons"], colour="white")
        x += m * k
    a, b = 0.5 + 1.5 * k, 0.5 + 3.75 * k
    c.path([(a, 2.6), (a, 3.1)], color=GREY, width=0.8)
    words(c, 0.35, 3.35, "naphtha, 3 tons", pos="right")
    c.path([(b, 1.55), (b, 1.2)], color=GREY, width=0.8)
    words(c, 0.35, 0.95, "light oils and carbolic acid, 1.5 tons", pos="right")
    e = 0.5 + 94.75 * k
    c.path([(e, 2.6), (e, 3.1)], color=GREY, width=0.8)
    words(c, 13.1, 3.35, "water, gas and loss, 10.5 tons", pos="left")
    c.path([(5.2, 3.35), (8.2, 3.35)], color=GREY, width=1.0, arrow="->")
    words(c, 6.7, 3.0, "the still gets hotter", colour="mutedtext")
    says(c, 13.1, 0.35, "measured: 100 tons of tar in a works of the 1870s")
