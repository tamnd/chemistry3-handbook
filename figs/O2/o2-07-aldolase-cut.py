"""O2, Chapter 7, fig:ald-aldolase. Fructose 1,6-bisphosphate, cut between C3 and C4, and its two halves."""

from _o2_07 import FULL, GIVE, TAKE, backward, chain, cutline, figure, page, say

H = 2.75
SUGAR = "P O C C(O) C(O) | C(O) C(=O) C O P"


@figure("o2-07-aldolase-cut", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above, fructose 1,6-bisphosphate in its open form, with its carbon atoms numbered: C1, C2 and C3 are orange, C4, C5 and C6 are blue. C2 has the C=O group. A dashed line cuts the bond between C3 and C4. "
            "Below, its two halves: glyceraldehyde 3-phosphate, an aldehyde, in blue, and dihydroxyacetone phosphate, a ketone, in orange. P is a phosphate group.")
def cut(c):
    page(c, FULL, H)
    _, at = chain(c, SUGAR, 6.75, 5.35, 0.82)
    cutline(c, at, 5, 6, 0.8)
    for n, number in ((8, 1), (7, 2), (6, 3), (5, 4), (4, 5), (3, 6)):
        high = n % 2 == 1
        say(c, at(n)[0] + (0.0 if high else 0), at(n)[1] + (-0.42 if high else 0.42), str(number), "mutedtext")
    upright(c, 6.75, 3.45, 2.75)
    chain(c, "P O C C(O) C(=O)", 3.3, 1.75, 0.76, "taker")
    chain(c, "C(O) C(=O) C O P", 10.2, 1.75, 0.76, "giver")
    say(c, 6.75, 1.75, "+")
    say(c, 3.3, 0.3, "glyceraldehyde 3-phosphate, the taker", TAKE)
    say(c, 10.2, 0.3, "dihydroxyacetone phosphate, the giver", GIVE)


def upright(c, x, high, low):
    """The balance arrow, turned: one half arrow down and one up."""
    for s in (-1, 1):
        a, b = (high, low) if s < 0 else (low, high)
        c.segment((x + 0.06 * s, a), (x + 0.06 * s, b), color="ink", width=0.9)
        c.segment((x + 0.06 * s, b), (x + 0.2 * s, b - 0.17 * s), color="ink", width=0.9)
