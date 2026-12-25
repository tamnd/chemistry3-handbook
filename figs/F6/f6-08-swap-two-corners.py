"""F6, Chapter 8, fig:smo-swap. Four different neighbours: one swap gives the mirror form, a second swap the first form again.
The interactive twin is interactive/swap-two-corners."""

from _f6_08 import ALL, FULL, HANDS, SOURCE, TETRA, arrow, canvas, figure, itertools, math, say, solid

FIRST = "RBYG"


def hand(kinds):
    """+1 or -1: the sense in which B, Y and G go round when R is seen in front."""
    p = {k: TETRA[i] for i, k in enumerate(kinds)}
    r, b, y = p["R"], p["B"], p["Y"]
    return round(math.copysign(1, r[0] * (b[1] * y[2] - b[2] * y[1]) - r[1] * (b[0] * y[2] - b[2] * y[0]) + r[2] * (b[0] * y[1] - b[1] * y[0])))


def swap(kinds, i, j):
    k = list(kinds)
    k[i], k[j] = k[j], k[i]
    return "".join(k)


assert all(hand(swap(FIRST, i, j)) == -hand(FIRST) for i, j in ALL)
assert all(hand(swap(swap(FIRST, *a), *b)) == hand(FIRST) for a, b in itertools.product(ALL, ALL))
ONE = swap(FIRST, 2, 3)
TWO = swap(ONE, 0, 1)


@figure("f6-08-swap-two-corners", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Three tetrahedra with a carbon atom in the middle and the letters R, B, Y, G at the corners. In the first R is at the top. Then Y and G change places: the mirror form. Then R and B change places: the first form again, but it is turned, with B at the top.")
def swaps(c):
    canvas(c, FULL, 2.0)
    for x, kinds, words in ((1.9, FIRST, "first form"), (6.73, ONE, "mirror form"), (11.56, TWO, "first form, turned")):
        solid(c, x, 2.35, 1.45, TETRA, kinds, turn=20, tilt=16, r=0.24, edges=ALL)
        say(c, x, 0.4, words, color=HANDS[hand(kinds) * hand(FIRST)])
    for x, words in ((4.31, "Y and G"), (9.14, "R and B")):
        arrow(c, (x - 0.75, 2.6), (x + 0.75, 2.6), SOURCE)
        say(c, x, 3.4, ["swap", words], color=SOURCE)
