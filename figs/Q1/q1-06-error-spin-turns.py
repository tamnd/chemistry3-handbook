"""Q1, Chapter 6, fig:spi-error-spin-turns. Two balls that turn are crossed out. Beside them: one question of a magnet and its two answers."""

from _q1_06 import BACK, GREY, INK, MOST, SQUARE, beam, cross, magnet, math, np, page, text, tint

from chb.figlib import figure

H = 2.1


@figure("q1-06-error-spin-turns", size=(MOST, H), kind="drawing",
        alt="Left two balls that turn in opposite directions, crossed out. Right a box with an arrow, the question. One beam enters and two leave, with the answers up and down.")
def turns(c):
    page(c, MOST, H)
    y = 3.1
    for x, s in ((1.55, 1), (4.05, -1)):
        for i in range(6):
            c.circle((x - 0.03 * i, y + 0.03 * i), 0.72 * (1 - i / 7), n=60, color=None, fill=tint(GREY, 0.45 + 0.08 * i), layer=BACK)
        c.circle((x, y), 0.72, n=70, color=GREY, width=0.9)
        a = np.linspace(math.radians(150), math.radians(390), 50)[::s]
        c.path([(x + 1.02 * math.cos(t), y + 0.28 * math.sin(t)) for t in a], color=INK, width=1.2, arrow="->")
    cross(c, 0.7, y - 1.3, 4.9, y + 1.3)
    text(c, 2.8, 0.7, "two balls that turn", INK, size="small")
    x = 8.4
    beam(c, (6.2, y), (x - 0.78, y))
    magnet(c, x, y, 0, h=1.7, name="up or down?")
    for s, w in ((1, "up"), (-1, "down")):
        beam(c, (x + 0.78, y + 0.42 * s), (x + 2.0, y + 0.42 * s))
        text(c, x + 2.05, y + 0.42 * s, w, INK, "right", gap=3)
    text(c, x + 0.2, 0.7, "one question, two answers", INK, size="small")
