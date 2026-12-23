"""O1, Chapter 6, fig:mir-tweezers. One heap, two heaps, and what each does to the light."""

from _o1_06 import ONE, OTHER, broad, crystal, dial, grey, page, tint, tube, words

from chb.figlib import FULL, figure

SPOTS = [(-0.95, 0.0), (-0.32, -0.08), (0.32, 0.02), (0.95, -0.05), (-0.63, 0.55), (0.0, 0.5), (0.64, 0.56), (0.0, 1.05)]
TURNS = [12, -35, 60, 5, 80, -12, 30, -60]
HANDS = [1, -1, 1, 1, -1, -1, 1, -1]
TURN = 25                                                # an example angle: the same size for both hands


def heap(c, x, y, hands, s=0.29):
    for (a, b), t, m in zip(SPOTS, TURNS, hands, strict=False):
        crystal(c, x + a, y + b, m, s, t, 0.7)


@figure("o1-06-pasteur-with-tweezers", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="At the left a heap of eight small crystals of two kinds. Arrows lead to two heaps of four crystals, one of each kind. The solution of the "
            "upper heap turns the light to the right, the solution of the lower heap turns it to the left by the same angle. Equal weights of both "
            "turn nothing.")
def tweezers(c):
    page(c, FULL, 2.75)
    assert HANDS.count(1) == HANDS.count(-1) == 4
    rows = {5.35: (1, "+", ONE, "one heap"), 1.45: (-1, "−", OTHER, "the other heap"), 3.4: (0, "0", "#475569", "equal weights")}
    heap(c, 1.6, 3.05, HANDS)
    words(c, 1.6, 2.1, "one heap, two kinds")
    for y, (m, sign, colour, name) in rows.items():
        if m:
            broad(c, (3.1, 3.4 + 0.45 * m), (4.1, y - 0.3 * m), 0.2)
            heap(c, 5.6, y - 0.05, [m] * 4)
            words(c, 5.6, y - 0.95, name, colour)
        else:
            grey(c, 5.6, y, name + " of both")
        c.segment((7.15, y), (7.75, y), color="muted", width=1.0, arrow="->")
        tube(c, 8.0, 10.1, y, 0.3, fill=tint(colour, 0.85))
        dial(c, 11.15, y, TURN * m, 0.55, ghost=0 if m else None)
        words(c, 12.35, y, "0" if not m else f"${'+' if m > 0 else '-'}$ angle", colour)
    grey(c, 9.05, 6.35, "dissolved in water")
    grey(c, 11.15, 6.35, "the light")
