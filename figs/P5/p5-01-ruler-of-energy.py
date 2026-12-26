"""P5, Chapter 1, fig:wlt-ruler-of-energy. The ruler of energy in steps of ten, with the heat of a room."""

from _p5_01 import BACK, FULL, SHAKE, TURN, WRONG, figure, heat, math, page, say, tint

H = 2.0
NAMES = {-1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: "10,000", 5: r"$10^5$", 6: r"$10^6$"}


@figure("p5-01-ruler-of-energy", size=(FULL, H), kind="graph",
        alt="An axis from 0.1 to a million waves for each centimetre with equal steps for each factor of ten. A red mark at 207 is the heat of a room. The part to the left of it is shaded green: knocks lift molecules. The part to the right is shaded orange: only light or a flame does.")
def draw(c):
    page(c, FULL, H)

    def x(v):
        return 0.7 + 1.72 * (math.log10(v) + 1)
    room = x(heat())
    for a, b, colour in ((x(0.1), room, TURN), (room, x(1e6), SHAKE)):
        c.polygon([(a, 1.65), (b, 1.65), (b, 2.75), (a, 2.75)], color=tint(colour, 0.6), width=0.4, fill=tint(colour, 0.85), layer=BACK)
    say(c, (x(0.1) + room) / 2, 2.2, "a knock from a neighbour is enough", pos="center", color=TURN, size="footnotesize")
    say(c, (room + x(1e6)) / 2, 2.2, "only light or a flame lifts them", pos="center", color=SHAKE)
    c.arrow((x(0.1), 1.65), (x(1e6) + 0.5, 1.65), width=1.0)
    for k, words in NAMES.items():
        c.tick((x(10 ** k), 1.65), (0, 1), length=5)
        say(c, x(10 ** k), 1.25, words, pos="center", size="small")
        for m in range(2, 10):
            if k < 6:
                c.tick((x(m * 10 ** k), 1.65), (0, 1), length=2.4)
    c.segment((room, 1.55), (room, 3.5), color=WRONG, width=2.0)
    say(c, room, 4.35, "the heat of a room, 298 K", pos="center", color=WRONG)
    say(c, room, 3.85, r"$207\ \text{cm}^{-1}$", pos="center", color=WRONG, size="normalsize")
    say(c, 13.4, 0.55, "energy as a wavenumber, $\\text{cm}^{-1}$", pos="left", color="mutedtext")
