"""F6, Chapter 3, fig:scp-four-three. The four elements as pairs of qualities, and the three principles as ways to behave."""

from _f6_03 import EARTH, FIRE, FULL, GREY, TODAY, W, WATER, canvas, card, figure, mid, say, tint

CORNERS = (("fire", FIRE, 0, 1), ("air", TODAY, 1, 1), ("water", WATER, 1, 0), ("earth", EARTH, 0, 0))
THREE = (("salt", "stays in the fire, has a taste"), ("sulfur", "burns, is oily"), ("mercury", "flies off, is a liquid"))


@figure("f6-03-four-and-three", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left a square with the four elements at the corners and a quality on each side: fire and air share hot, air and water share moist, water and earth share cold, earth and fire share dry. "
            "Right three boxes: salt stays in the fire and has a taste; sulfur burns and is oily; mercury flies off and is a liquid.")
def both(c):
    canvas(c, FULL, 2.4)
    say(c, 3.3, 5.75, r"\textbf{Four elements}", size="")
    x, y = (1.1, 5.5), (0.9, 4.4)
    for a, b in (((0, 1), (1, 1)), ((1, 1), (1, 0)), ((1, 0), (0, 0)), ((0, 0), (0, 1))):
        c.segment((x[a[0]], y[a[1]]), (x[b[0]], y[b[1]]), color=GREY, width=1.6)
    for name, colour, i, j in CORNERS:
        c.circle((x[i], y[j]), 0.72, color=colour, fill=tint(colour, 0.8), width=1.3)
        say(c, x[i], y[j], r"\textbf{" + name + "}")
    for words, u, v in (("hot", 3.3, y[1]), ("moist", x[1], 2.65), ("cold", 3.3, y[0]), ("dry", x[0], 2.65)):
        c.rounded_rect(u - 0.55, v - 0.24, u + 0.55, v + 0.24, 0.08, color=None, fill="white")
        say(c, u, v, words)
    mid(c, 3.3, 2.65, ["Neighbours share", "one quality."], color=GREY)
    say(c, 10.2, 5.75, r"\textbf{Three principles}", size="")
    for k, (name, words) in enumerate(THREE):
        y0 = 3.75 - 1.65 * k
        card(c, 7.1, y0, W - 0.1, y0 + 1.4)
        say(c, 7.4, y0 + 0.97, r"\textbf{" + name + "}", pos="right")
        say(c, 7.4, y0 + 0.42, words, pos="right")
