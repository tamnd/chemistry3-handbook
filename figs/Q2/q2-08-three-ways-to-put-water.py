"""Q2, Chapter 8, fig:sur-three-ways. An ion in a smooth body, in a few molecules, and in a box full of molecules."""
from _q2_08 import FULL, SEA, figure, ion, lines, math, page, sea, tint, water


def ring(c, p, r, n, s, shift=30):
    for k in range(n):
        a = 360 / n * k + shift
        water(c, (p[0] + r * math.cos(math.radians(a)), p[1] + r * math.sin(math.radians(a))), a + 180, s)


@figure("q2-08-three-ways-to-put-water", size=(FULL, 2.7), kind="particles",
        alt="Three squares with the same ion in the middle. Left, an even blue body with a round hole for the ion. Middle, six water molecules around the ion in a larger hole, and the even blue body outside. Right, a box with 26 water molecules and no even body.")
def chart(c):
    page(c, FULL, 2.7)
    for x, a, b in ((2.2, "a smooth body", "1 number"), (6.73, "a few molecules", "and a smooth body"), (11.26, "a full box", "of molecules that move")):
        lines(c, x, 1.15, a, b, step=0.48)
    y = 4.1
    for x in (2.2, 6.73):
        sea(c, x - 2.1, y - 2.3, x + 2.1, y + 2.3, k=0.75)
    c.circle((2.2, y), 0.62, color=SEA, fill="white", width=1.0)
    c.circle((6.73, y), 1.75, color=SEA, fill="white", width=1.0)
    c.path([(9.16, y - 2.3), (13.36, y - 2.3), (13.36, y + 2.3), (9.16, y + 2.3)], color="muted", width=0.9, closed=True)
    for x in (2.2, 6.73, 11.26):
        ion(c, (x, y), 0.45, "-")
    ring(c, (6.73, y), 1.15, 6, 0.52)
    ring(c, (11.26, y), 1.05, 6, 0.46)
    k = 0
    for i in range(6):
        for j in range(6):
            q = (9.68 + 0.64 * i, y - 1.85 + 0.74 * j)
            if math.dist(q, (11.26, y)) > 1.62:
                water(c, (q[0] + 0.07 * math.sin(5 * i + j), q[1] + 0.06 * math.cos(3 * j + i)), 47 * (3 * i + 5 * j) % 360, 0.42)
                k += 1
    assert k == 20
