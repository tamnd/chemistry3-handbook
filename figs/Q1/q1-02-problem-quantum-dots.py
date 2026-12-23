"""Q1, Chapter 2, fig:box-problem-quantum-dots. Cubes of an invented substance with sides of 3, 4, 5 and 6 nm, and the light that comes out of them."""

from _q1_02 import BOX, FULL, HC, INK, KINETIC, TOTAL, light, page, text, tint

from chb.figlib import figure

COLOURS = "real"
H = 3.0
SIDES = (3, 4, 5, 6)


def photon(a):
    return 1.70 + 3 * BOX / a ** 2 * (1 / 0.13 + 1 / 0.45)


WAVES = [HC / photon(a) for a in SIDES]
assert [round(w) for w in WAVES] == [421, 517, 577, 617]


@figure("q1-02-problem-quantum-dots", size=(FULL, H), kind="drawing",
        alt="Four cubes that grow from left to right, with sides of 3, 4, 5 and 6 nanometres, in violet, green, yellow and orange-red. Under each one are two levels with an arrow down between them, longest for the smallest "
            "cube, and the wavelength: 421, 517, 577 and 617 nanometres.")
def dots(c):
    page(c, FULL, H)
    for i, (a, w) in enumerate(zip(SIDES, WAVES)):
        x, s = 1.9 + 3.2 * i, 0.32 * a
        col = light(w)
        x0, y0, d = x - s / 2 - 0.12 * s, 4.9, 0.32 * s
        for pts, k in ((((0, 0), (s, 0), (s, s), (0, s)), 0.0), (((0, s), (s, s), (s + d, s + d), (d, s + d)), 0.45), (((s, 0), (s + d, d), (s + d, s + d), (s, s)), 0.25)):
            c.path([(x0 + p, y0 + q) for p, q in pts], closed=True, color=INK, fill=tint(col, k), width=0.7)
        text(c, x, y0, f"{a} nm", INK, "below", gap=5)
        low, high = 1.1, 1.1 + 0.95 * photon(a)
        for y in (low, high):
            c.segment((x - 0.75, y), (x + 0.75, y), color=TOTAL, width=1.6)
        c.arrow((x, high), (x, low), color=KINETIC, width=1.5)
        text(c, x, (low + high) / 2, f"{photon(a):.2f} eV", KINETIC, "right", gap=4)
        text(c, x, 0.55, f"{w:.0f} nm", INK)
