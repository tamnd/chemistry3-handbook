"""O2, Chapter 7, fig:ald-cards. The ten cards of the lab, and one pair that is laid together."""

from _o2_07 import FULL, GIVE, TAKE, band, chain, cross, figure, np, page, say, tint

H = 3.3


@figure("o2-07-carbon-count-cards", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two rows of five cards and a pair below. Orange cards: methanal and 2,2-dimethylpropanal are pale and crossed out; ethanal has 3 in its ring, propanal 2 and 2-methylpropanal 1. Blue cards: the same five molecules with the C=O at the left end. Below, the orange card propanal and the blue card ethanal, a dashed pencil line from the ring to the C=O carbon, and the product with five carbon atoms in two colours.")
def draw(c):
    page(c, FULL, H)
    wide = 2.6
    say(c, 0.1, 8.15, "givers", GIVE, "right")
    say(c, 0.1, 5.75, "takers", TAKE, "right")
    for k, (g, t, n) in enumerate(((None, "C(=O)", 0), ("C C(=O)", "C(=O) C", 3), ("C C C(=O)", "C(=O) C C", 2), ("C C(C) C(=O)", "C(=O) C(C) C", 1), ("C C(C)(C) C(=O)", "C(=O) C(C)(C) C", 0))):
        x = 0.05 + (wide + 0.09) * k
        out = k in (0, 4)
        card(c, x, 6.05, wide, 1.85, GIVE, out)
        m = (x + wide / 2, 7.0)
        d, at = chain(c, g or t, m[0], m[1], 0.62, "giver", r=0.2)
        if k:
            number(c, at(1 if k == 1 else 2), n)
        if out:
            cross(c, x + wide - 0.3, 6.35)
        card(c, x, 3.65, wide, 1.85, TAKE)
        chain(c, t, m[0], 4.6, 0.62, "taker", r=0.2)
    card(c, 0.05, 0.1, 3.1, 2.7, GIVE)
    _, a = chain(c, "C C C(=O)", 1.5, 1.6, 0.76, "giver")
    number(c, a(2), 2)
    card(c, 3.3, 0.1, 2.6, 2.7, TAKE)
    _, b = chain(c, "C(=O) C", 4.65, 1.6, 0.76, "taker")
    p, q = np.asarray(a(2)), np.asarray(b(1))
    s = np.linspace(0, 1, 30)
    way = [tuple((1 - u) ** 2 * p + 2 * u * (1 - u) * np.array([(p[0] + q[0]) / 2, 0.0]) + u ** 2 * (q - (0.05, 0.05))) for u in s]
    c.path([w for w in way if w[1] < p[1] - 0.2 or w[0] > p[0] + 0.3], color="mutedtext", width=1.3, dash="dashed")
    c.path([(6.3, 1.45), (7.1, 1.45)], color="ink", width=0.9, arrow="->")
    _, at = chain(c, "C(=O) C(C) | C(O) C", 9.2, 1.45, 0.76, shade=False)
    for i, j in ((1, 2), (2, 20)):
        band(c, [at(i), at(j)], GIVE, 0.25)
    band(c, [at(3), at(4)], TAKE, 0.25)
    say(c, 11.05, 1.45, "$3 + 2 = 5$", pos="right")


def card(c, x, y, wide, high, colour, out=False):
    """A card with rounded corners."""
    c.rounded_rect(x, y, x + wide, y + high, 0.12, color="muted" if out else colour, width=1.0, dash="dashed" if out else "solid", fill=tint(colour, 0.97))


def number(c, p, n):
    """The ring on an alpha carbon with the number of its H atoms."""
    c.circle(tuple(p), 0.21, color="#BE123C", width=1.1, fill="white")
    say(c, p[0], p[1], str(n), "#BE123C")
