"""Q1, Chapter 6, fig:spi-error-opposite-spins-attract. Two magnets that cling are crossed out. In the orbital each electron is pulled to the nucleus, and the two push each other."""

from _q1_06 import BACK, INK, KINETIC, MOST, POTENTIAL, SQUARE, WALL, cross, electron, math, nucleus, page, spin, text, tint

from chb.figlib import figure

H = 2.35


@figure("q1-06-error-opposite-spins-attract", size=(MOST, H), kind="drawing",
        alt="Left two bar magnets side by side with opposite poles together, crossed out. Right a round cloud with a nucleus of the charge plus 2 and two electrons. An arrow goes from each electron to the nucleus, and two broken arrows push the electrons apart.")
def attract(c):
    page(c, MOST, H)
    y = 3.4
    for x, up in ((2.35, True), (3.15, False)):
        for s in (1, -1):
            north = (s > 0) == up
            c.path([(x - 0.38, y), (x + 0.38, y), (x + 0.38, y + 1.25 * s), (x - 0.38, y + 1.25 * s)], closed=True, color=INK, fill=tint(KINETIC, 0.5) if north else tint(WALL, 0.65), width=0.9)
            text(c, x, y + 0.65 * s, "N" if north else "S", INK, size="small")
    cross(c, 1.2, y - 1.6, 4.3, y + 1.6)
    text(c, 2.75, 0.65, "two magnets that cling", INK, size="small")
    x = 8.7
    for i in range(10):
        c.circle((x, y), 1.95 * (1 - i / 10), n=80, color=None, fill=tint(SQUARE, 0.94 - 0.03 * i), layer=BACK)
    nucleus(c, x, y, 0.24, words="2+")
    for s, up in ((-1, True), (1, False)):
        px, py = x + s * 1.2, y + 0.7
        electron(c, px, py, 0.17, INK)
        spin(c, px + 0.36 * s, py, up, 0.24, 1.2, INK)
        d = math.hypot(1.2, 0.7)
        c.arrow((px - s * 0.25 * 1.2 / d, py - 0.25 * 0.7 / d), (x + s * 0.34 * 1.2 / d, y + 0.34 * 0.7 / d), color=POTENTIAL, width=1.6)
        c.arrow((x + s * 0.12, y + 0.98), (x + s * 0.92, y + 0.98), color=KINETIC, width=1.3, dash="dashed")
    text(c, x, y + 1.08, "push", KINETIC, "above", gap=2)
    text(c, x, y - 0.75, "pull", POTENTIAL)
    text(c, x, 0.65, "one cheap orbital, room for two", INK, size="small")
