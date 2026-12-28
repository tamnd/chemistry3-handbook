"""E3, Chapter 9, fig:nos-no-map. The old map of the tongue, crossed out, and a tongue with taste buds along its edge and at the back."""

from _e3_09 import (
    FULL,
    GREY,
    TASTE,
    TONGUE,
    cross,
    figure,
    lines,
    math,
    page,
    panel,
    smooth,
    words,
)


def tongue(c, x, y, k=1.0):
    """A tongue seen from above with its tip below. Gives its half width at a height."""
    half = [(0.0, 0.0), (0.75, 0.22), (1.2, 0.95), (1.38, 1.9), (1.4, 2.9), (1.2, 3.7), (0.6, 4.05), (0.0, 3.95)]
    p = [(x + k * a, y + k * b) for a, b in half] + [(x - k * a, y + k * b) for a, b in half[-2:0:-1]]
    c.polygon(smooth(p, True), fill=TONGUE, color=TASTE, width=1.3)
    c.segment((x, y + 0.9 * k), (x, y + 2.9 * k), color="#D9778A", width=1.0)


@figure("e3-09-no-map-on-the-tongue", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, a tongue with four areas named bitter, sour, salty and sweet, crossed out. Right, a tongue with small groups of taste "
            "buds along its whole edge and at its back, and the words sweet, sour, salty, bitter and umami for each of them.")
def no_map(c):
    page(c, FULL, 2.6)
    for x, name in ((3.4, "the old map"), (10.06, "a better picture")):
        panel(c, x - 3.2, 0.15, x + 3.2, 5.85, GREY, 0.97)
        words(c, x, 6.22, name)
    tongue(c, 3.4, 0.6, 1.2)
    for x, y, t in ((3.4, 4.75, "bitter"), (2.35, 3.3, "sour"), (4.45, 3.3, "sour"), (2.28, 2.2, "salty"), (4.52, 2.2, "salty"), (3.4, 1.05, "sweet")):
        words(c, x, y, t)
    for p, q in (((1.85, 4.2), (4.95, 4.2)), ((1.85, 2.65), (2.85, 2.6)), ((3.95, 2.6), (4.95, 2.65)), ((2.75, 1.4), (4.05, 1.4))):
        c.segment(p, q, color=TASTE, width=1.0, dash="dashed")
    cross(c, 3.4, 2.95, 2.1, width=4.0)
    tongue(c, 8.75, 0.6, 1.2)
    n = 0
    for a, b in ((0.42, 0.3), (0.8, 0.72), (1.02, 1.3), (1.12, 1.95), (1.13, 2.6), (1.05, 3.2)):
        for s in (-1, 1):
            c.circle((8.75 + s * 1.2 * a, 0.6 + 1.2 * b), 0.13, fill="white", color=TASTE, width=1.4)
            n += 1
    for k in (1, 2, 3):
        t = (k - 2) * 0.42
        c.circle((8.75 + 1.2 * t, 0.6 + 1.2 * (3.62 - 0.16 * abs(k - 2) * 1.2)), 0.13, fill="white", color=TASTE, width=1.4)
        n += 1
    assert n == 15 and math.isclose(1.2 * 0.42, 0.504)
    lines(c, 11.9, 3.3, ("in each group:", "sweet", "sour", "salty", "bitter", "umami"), leading=0.5)
    c.segment((10.25, 3.0), (10.9, 3.3), color=GREY, width=0.8)
