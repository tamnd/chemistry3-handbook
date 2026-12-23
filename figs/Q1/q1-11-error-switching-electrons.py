"""Q1, Chapter 11, fig:pic-error-switching. The idea of thrown balls, crossed out, beside a cloud that stands still."""

from _q1_11 import KINETIC, NARROW, SQUARE, bow, cloud, cross, electron, figure, page, proton, text

H = 2.6


@figure("q1-11-error-switching-electrons", size=(NARROW, H), kind="drawing",
        alt="Left, crossed out in red: two protons and two balls that fly to and fro between them on bent arrows. Right: one cloud of lines round two protons, without any arrow, and under it the function A of 1 times B of 2 plus B of 1 times A of 2.")
def switching(c):
    page(c, NARROW, H)
    y = 3.9
    for s in (-1, 1):
        proton(c, 2.95 + 1.6 * s, y, 0.22)
    for h in (0.45, 1.1):
        bow(c, (1.55, y + 0.3), (4.35, y + 0.3), h)
        bow(c, (4.35, y - 0.3), (1.55, y - 0.3), h)
    electron(c, 3.1, y + 1.4)
    electron(c, 2.7, y - 1.4)
    cross(c, 0.7, 2.1, 5.2, 5.7)
    text(c, 2.95, 0.95, "balls, thrown to and fro", KINETIC, size="small", gap=0)
    x = 9.4
    cloud(c, (x, y), 0.62)
    for s in (-1, 1):
        proton(c, x + s * 0.7 * 0.62, y, 0.13)
    text(c, x, 0.95, "one cloud that stands still", SQUARE, size="small", gap=0)
    text(c, x, 0.45, r"$\mathrm{A}(1)\,\mathrm{B}(2) + \mathrm{B}(1)\,\mathrm{A}(2)$", size="small", gap=0)
