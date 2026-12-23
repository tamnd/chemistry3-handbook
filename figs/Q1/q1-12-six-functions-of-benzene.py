"""Q1, Chapter 12, fig:huc-six-functions-of-benzene. The six functions from above, ordered by their levels."""

from _q1_12 import BACK, FULL, STRUT, corners, lobes, math, matrix, np, page, ring, sticks

from chb.figlib import figure

T = np.arange(6) * math.pi / 3
# x, function, angles of the lines where the sign changes (from the corner at the bottom), the place on the page
SIX = (
    (2, np.ones(6), (), (6.9, 1.35)),
    (1, np.cos(T), (90,), (4.9, 3.55)), (1, np.sin(T), (0,), (8.9, 3.55)),
    (-1, np.cos(2 * T), (45, 135), (4.9, 5.75)), (-1, np.sin(2 * T), (0, 90), (8.9, 5.75)),
    (-2, np.cos(3 * T), (30, 90, 150), (6.9, 7.95)),
)


@figure("q1-12-six-functions-of-benzene", size=(FULL, 3.55), kind="orbital",
        alt="Six hexagons with discs at their corners, in four rows. Bottom, x is 2: six equal blue discs. Next row, x is 1: two hexagons with one dashed line each "
            "between a blue half and an orange half. Next row, x is minus 1: two hexagons with two dashed lines. Top, x is minus 2: blue and orange by turns, with "
            "three dashed lines.")
def six(c):
    page(c, FULL, 3.55)
    a, total = matrix(6, ring(6)), np.zeros(6)
    for x, f, cuts, at in SIX:
        f = f / np.linalg.norm(f)
        assert np.allclose(a @ f, x * f)
        if x > 0:
            total += 2 * f**2
        p = corners(6, 0.62, at)
        sticks(c, p, ring(6), width=1.2, color="muted", layer=BACK)
        lobes(c, p, f, scale=0.55, size="scriptsize")
        for t in cuts:
            d = math.radians(t - 90)
            c.segment((at[0] - 1.02 * math.cos(d), at[1] - 1.02 * math.sin(d)), (at[0] + 1.02 * math.cos(d), at[1] + 1.02 * math.sin(d)), width=0.9, dash="dashed")
    assert np.allclose(total, 1)
    names = {2: r"\alpha + 2\beta", 1: r"\alpha + \beta", -1: r"\alpha - \beta", -2: r"\alpha - 2\beta"}
    for x, y in ((2, 1.35), (1, 3.55), (-1, 5.75), (-2, 7.95)):
        c.label((2.6, y), names[x], pos="left", gap=0)
        c.text((10.9, y), STRUT + {2: "two electrons", 1: "four electrons", -1: "empty", -2: "empty"}[x], pos="right", gap=0, color="ink" if x > 0 else "muted")
    c.segment((1.0, 4.65), (13.2, 4.65), color="light", width=0.8, layer=BACK)
