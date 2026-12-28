"""Q2, Chapter 1, fig:pln-bottle. Four steps from a glass of ethanol to one still molecule."""
from _q2_01 import BAD, ETHANOL, FILL, FULL, card, ethanol, figure, lines, middle, molecule, page, tint


@figure("q2-01-from-bottle-to-model", size=(FULL, 3.0), kind="drawing",
        alt="Five pictures from left to right with arrows between them. A glass, a crowd of molecules, one molecule in empty space with three shapes laid over each other, one shape, and the same shape with a pin at each nucleus. "
            "Under the arrows stands in red what falls away: the neighbours, the medium, the other shapes, motion and temperature.")
def bottle(c):
    page(c, FULL, 3.0)
    xs = [1.35 + 2.69 * i for i in range(5)]
    for i, x in enumerate(xs):
        card(c, x - 1.05, 3.55, x + 1.05, 6.25, color="muted", fill=tint("#3B82F6", 0.86) if i == 1 else "white")
    c.polygon([(0.88, 4.0), (1.82, 4.0), (1.9, 5.2), (0.8, 5.2)], color=None, fill=tint("#3B82F6", 0.8), layer=FILL)
    c.path([(0.72, 5.85), (0.86, 3.95), (1.84, 3.95), (1.98, 5.85)], color="ink", width=1.3)
    for (dx, dy), turn, tilt in (((-0.42, 0.9), 10, 0), ((0.5, 0.3), 200, 30), ((-0.42, -0.35), 100, 60), ((0.4, -0.95), 300, -30)):
        middle(c, ETHANOL, turn, tilt, 0.25, (xs[1] + dx, 4.9 + dy), ethanol(120 if turn > 100 else 0))
    for twist in (120, -120):
        molecule(c, ETHANOL, turn=15, tilt=15, scale=0.42, at=(xs[2], 4.9), xyz=ethanol(twist), ghost=True)
    for x in xs[2:]:
        molecule(c, ETHANOL, turn=15, tilt=15, scale=0.42, at=(x, 4.9), xyz=ethanol())
    c.path([(xs[2] - 0.75, 5.75), (xs[2] - 0.2, 6.0), (xs[2] + 0.5, 5.85)], color="#B45309", width=1.0, arrow="<->")
    c.path([(xs[3] - 0.35, 5.95), (xs[3], 6.05), (xs[3] + 0.35, 5.95)], color="#B45309", width=1.0, arrow="<->")
    for x, words in zip(xs, (("the glass",), ("a crowd",), ("a gas:", "one, all shapes"), ("one shape", "that trembles"), ("one still", "arrangement")), strict=True):
        lines(c, x, 7.15 if len(words) == 2 else 6.75, *words)
    for i, words in enumerate((("glass, air,", "the rest"), ("the neighbours,", "the medium"), ("the other", "shapes"), ("motion,", "temperature"))):
        x = (xs[i] + xs[i + 1]) / 2
        c.arrow((x - 0.24, 4.9), (x + 0.24, 4.9), color="ink", width=1.6)
        c.arrow((x, 3.45), (x, 2.1), color=BAD, width=1.0)
        lines(c, x, 1.7, *words, color=BAD)
    c.segment((0.3, 0.75), (13.2, 0.75), color="light", width=0.8)
    lines(c, 6.75, 0.4, "from left to right the picture gets simpler, and it loses more", color="muted")
