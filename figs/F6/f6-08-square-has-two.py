"""F6, Chapter 8, fig:smo-square. A flat carbon atom with two hydrogens and two chlorines, side by side and face to face."""

from _f6_08 import FULL, INK, SLIP, SOURCE, canvas, figure, itertools, mark, polar, say

KINDS = {min(tuple((s * m + t) % 4 for m in p) if (s * p[0] + t) % 4 < (s * p[1] + t) % 4 else tuple((s * m + t) % 4 for m in reversed(p)) for s in (1, -1) for t in range(4)) for p in itertools.combinations(range(4), 2)}
assert KINDS == {(0, 1), (0, 2)}


def flat(c, x, y, words, r=1.25):
    """A carbon atom in the middle of a square with four neighbours at the top, right, bottom and left."""
    p = [(x + polar(45 + 90 * k, r)[0], y + polar(45 + 90 * k, r)[1]) for k in range(4)]
    c.path(p, closed=True, color="#9AA5B1", width=0.9)
    for q, w in zip(p, words, strict=True):
        c.segment((x, y), q, color=INK, width=1.5)
        mark(c, *q, w, 0.27, size="footnotesize")
    mark(c, x, y, "C", 0.27, size="footnotesize")


@figure("f6-08-square-has-two", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Two squares with C in the middle and H, H, Cl, Cl at the corners. In the left one the two Cl are neighbours, in the right one they are opposite each other. Between the two stands a sign of not equal. At the right the text: the drawing gives 2, the shelf has 1.")
def two(c):
    canvas(c, FULL, 1.75)
    flat(c, 1.9, 2.75, ("Cl", "Cl", "H", "H"))
    flat(c, 6.5, 2.75, ("Cl", "H", "Cl", "H"))
    c.text((4.2, 2.75), r"\Large$\neq$", color=SOURCE)
    say(c, 1.9, 0.6, "side by side")
    say(c, 6.5, 0.6, "face to face")
    say(c, 9.2, 3.35, [r"the flat drawing gives \textbf{2}", r"the shelf has \textbf{1}"], pos="right")
    say(c, 9.2, 1.95, "one bottle too many", pos="right", color=SLIP)
