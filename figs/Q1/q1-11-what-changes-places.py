"""Q1, Chapter 11, fig:pic-what-changes-places. Three things that people call exchange."""

from _q1_11 import FULL, H2, INK, KINETIC, SQUARE, area, bow, cross, electron, figure, math, np, page, proton, text, tint

H = 2.6
S, A, B, _, J, _, K = H2.areas(1.6)
X = 2 * S * B + K + S * S / 1.6
assert round(X, 2) == -0.64


@figure("q1-11-what-changes-places", size=(FULL, H), kind="drawing",
        alt="Three panels. A step on paper: the product A of 1 times B of 2, and two bent arrows to A of 2 times B of 1. An area: two round clouds with their common region dark, and the number minus 0.64 hartree at 1.6 bohr. A traffic: two balls that fly between two protons, struck out in red, with the words in no formula.")
def three(c):
    page(c, FULL, H)
    w, top = 4.2, 5.75
    x = [0.12 + i * (w + 0.31) for i in range(3)]
    for a, words in zip(x, ("a step on paper", "an area", "a traffic"), strict=True):
        c.rounded_rect(a, 0.15, a + w, top, 0.15, color="light", width=0.8)
        text(c, a + w / 2, top + 0.4, words, size="small")
    a = x[0] + w / 2
    text(c, a, 4.6, r"$\mathrm{A}(1)\,\mathrm{B}(2)$", size="large", gap=0)
    text(c, a, 2.2, r"$\mathrm{A}(2)\,\mathrm{B}(1)$", size="large", gap=0)
    c.arrow((a - 0.35, 4.2), (a + 0.55, 2.6), color=INK, width=1.0)
    c.arrow((a + 0.6, 4.2), (a - 0.3, 2.6), color=INK, width=1.0)
    text(c, a, 0.85, "write 2 for 1", gap=0)
    text(c, a, 0.45, "and 1 for 2", gap=0)
    a, y, r, d = x[1] + w / 2, 3.45, 1.15, 0.62
    for s in (-1, 1):
        c.circle((a + s * d, y), r, n=80, color=SQUARE, width=0.9, fill=tint(SQUARE, 0.88), opacity=0.6)
    t = math.acos(d / r)
    lens = [(a - d + r * math.cos(v), y + r * math.sin(v)) for v in np.linspace(-t, t, 40)] + [(a + d - r * math.cos(v), y + r * math.sin(v)) for v in np.linspace(t, -t, 40)]
    area(c, lens, SQUARE, 0.45)
    c.path(lens, closed=True, color=SQUARE, width=0.9, fill=tint(SQUARE, 0.45))
    for s in (-1, 1):
        proton(c, a + s * d, y, 0.12)
    text(c, a, 0.85, "a number:", gap=0)
    text(c, a, 0.45, r"$-0.64\ E_\mathrm{h}$ at 1.6 bohr", gap=0)
    a = x[2] + w / 2
    for s in (-1, 1):
        proton(c, a + 1.25 * s, y, 0.18)
    bow(c, (a - 1.05, y + 0.3), (a + 1.05, y + 0.3), 0.7)
    bow(c, (a + 1.05, y - 0.3), (a - 1.05, y - 0.3), 0.7)
    electron(c, a + 0.1, y + 1.0)
    electron(c, a - 0.1, y - 1.0)
    cross(c, a - 1.7, 2.0, a + 1.7, 4.9)
    text(c, a, 0.65, "in neither formula", KINETIC, gap=0)
