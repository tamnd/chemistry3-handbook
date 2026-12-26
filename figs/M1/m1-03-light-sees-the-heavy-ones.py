"""M1, Chapter 3, fig:avg-light. Twice the mass, twice the wave, four times the light; and what this does in a crowd."""

from _m1_03 import FULL, GREY, MASS, NUM, SOFT, bold, coil, figure, math, page, rect, say, tint

CROWD = [(9, 1), (1, 9)]                                # nine small chains of mass 1 and one of mass 9
LIGHT = [n * m * m for n, m in CROWD]
assert LIGHT == [9, 81]


def wave(c, x, y, high, ink):
    c.path([(x + 0.02 * k, y + high * math.sin(2 * math.pi * k / 45)) for k in range(136)], color=ink, width=1.6)


@figure("m1-03-light-sees-the-heavy-ones", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="Upper part, a row for a chain of mass 1 and a row for a chain of mass 2. The wave of the second is twice as high, and its light is four small squares against one. Lower part: nine small coils send 9 squares of light, and one coil of "
            "the same mass as all nine together sends 81.")
def light(c):
    page(c, FULL, 2.9)
    for x, words in ((0.2, "a chain"), (3.0, "its wave"), (7.3, "its light")):
        say(c, x, 6.95, bold(words), pos="right")
    for y, m, r, ink in ((6.05, 1, 0.27, NUM), (4.85, 2, 0.38, MASS)):
        coil(c, 0.75, y, r, 7, ink, 1.3)
        say(c, 1.4, y, f"mass {m}", pos="right", color=ink)
        wave(c, 3.0, y, 0.21 * m, ink)
        for k in range(m * m):
            rect(c, 7.3 + 0.36 * (k % 2), y - 0.17 * m + 0.36 * (k // 2), 7.62 + 0.36 * (k % 2), y - 0.17 * m + 0.32 + 0.36 * (k // 2), ink, tint(ink, 0.5), 0.8)
        say(c, 8.4, y, ["1 times 1"] if m == 1 else ["2 times 2: four times as bright"], pos="right", color=ink)
    c.segment((0.2, 4.1), (13.3, 4.1), color=SOFT, width=0.8)
    say(c, 0.2, 3.7, bold("a crowd: the same mass on both sides"), pos="right")
    for k in range(9):
        coil(c, 0.6 + 0.68 * (k % 3), 2.65 - 0.68 * (k // 3), 0.25, 20 + k, NUM, 1.0)
    coil(c, 8.15, 1.95, 0.78, 3, MASS, 1.5)
    s = 0.2
    for x0, n, ink, words in ((2.9, 9, NUM, "9 squares of light"), (9.6, 81, MASS, "81 squares of light")):
        for k in range(n):
            i, j = (k % 9, k // 9)
            rect(c, x0 + s * i, 2.9 - s * j, x0 + s * i + 0.8 * s, 2.9 - s * j - 0.8 * s, ink, tint(ink, 0.5), 0.5)
        say(c, x0, 0.75, bold(words), pos="right", color=ink)
    say(c, 0.2, 0.25, "nine chains of mass 1", pos="right", color=GREY)
    say(c, 7.3, 0.25, "one chain of mass 9", pos="right", color=GREY)
