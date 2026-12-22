"""P1, Chapter 6, fig:orb-two-spots. The plate behind the magnet: no field, what compass needles would give, and what silver
atoms gave. Simulated with the sizes of the plate of 1922: 1.1 mm long, 0.2 mm between the two lines in the middle."""

import random

from _p1_06 import SHADE, page, speckle

from chb.figlib import FULL, figure

LONG, APART, THICK = 1.1, 0.2, 0.012       # mm: the length, the distance of the lines in the middle, the spread of a line
S = 3.3 / LONG                             # cm for 1 mm


def plate(kind, count=2600, seed=22):
    """Places of atoms in mm. kind: 0 without a field, 1 needles in all directions, 2 two directions only."""
    rnd, out = random.Random(seed), []
    while len(out) < count:
        x = rnd.uniform(-LONG / 2, LONG / 2)
        most = APART / 2 * (1 - (2 * x / LONG) ** 2)        # the field is strongest under the edge, in the middle
        turn = {0: 0.0, 1: rnd.uniform(-1, 1), 2: rnd.choice((-1, 1))}[kind]
        out.append((x, most * turn * rnd.gauss(1, 0.08) + rnd.gauss(0, THICK)))
    return out


_mid = [y for x, y in plate(2) if abs(x) < 0.1]
assert not [y for y in _mid if abs(y) < 0.03] and 0.09 < sum(map(abs, _mid)) / len(_mid) < 0.105


@figure("p1-06-two-spots", size=(FULL, 1.7), kind="graph",
        alt="Three pictures of silver on a glass plate. Without the magnet: one thin line. What needles in all directions "
            "would give: a filled shape like an almond. What was found: two curved lines, open in the middle and joined at "
            "both ends, like the outline of two lips.")
def spots(c):
    page(c, 13.46, 4.3)
    for kind, x, words in ((0, 2.2, "no field"), (1, 6.73, "expected from needles"), (2, 11.26, "found")):
        speckle(c, ((x + S * a, 2.5 + 2 * S * b) for a, b in plate(kind)), colour="#334155", size=0.9)
        c.text((x, 0.5), words, pos="center", gap=0)
    c.segment((0.55, 3.75), (0.55 + 0.5 * S, 3.75), color=SHADE, width=1.2)
    c.text((0.55 + 0.25 * S, 3.75), "0.5 mm", pos="above", gap=2, size="footnotesize")
