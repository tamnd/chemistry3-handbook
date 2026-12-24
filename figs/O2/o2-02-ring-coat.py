"""O2, Chapter 2, fig:add-ring-coat. Cyclohexanone with ethane-1,2-diol, and the molecules counted on both sides for two kinds of coat."""

from _o2_02 import CENTRE, FULL, NEW, OLD, both, card, ce, figure, molecules, page, ring, say, sk, word

H = 3.2


def balls(c, x, y, colours):
    for i, k in enumerate(colours):
        c.circle((x + 0.6 * i, y), 0.22, color=k, width=1.0, fill=k)


@figure("o2-02-ring-coat", size=(FULL, H), aspect="auto", kind="structure",
        alt="Above: cyclohexanone and ethane-1,2-diol are in balance with an acetal that has a ring of five and with water. The moves are A, L and A. The balance is open: no constant is "
            "known to us. Below: with two alcohol molecules three molecules become two; with one diol two molecules become two.")
def ring_coat(c):
    page(c, FULL, H)
    y = 6.0
    a = sk(c, "cyclohexanone", 1.4, y, bond=0.7, turn=90)
    c.text((2.95, y), "$+$")
    sk(c, "ethane-1-2-diol", 4.4, y, bond=0.7)
    both(c, (6.15, y), 1.1)
    word(c, "A L A", 6.1, y + 0.62)
    say(c, 6.7, y - 0.5, "open")
    d = sk(c, "cyclohexanone-ring-acetal", 9.5, y, bond=0.7, turn=90)
    c.text((11.55, y), "$+$")
    c.text((12.4, y), ce("H2O"))
    ring(c, a.atom(2), CENTRE, 0.17)
    ring(c, d.atom(5), CENTRE, 0.17)
    say(c, 9.5, 4.35, "a ring of five", colour="mutedtext")
    for x0, head, left, right, words in ((0.05, "with two alcohol molecules", (OLD, NEW, NEW), (CENTRE, "#6B7280"), "3 become 2: freedom is lost"),
                                         (6.8, "with one diol", (OLD, NEW), (CENTRE, "#6B7280"), "2 become 2: freedom stays")):
        card(c, x0, 0.1, x0 + 6.6, 3.8)
        say(c, x0 + 3.3, 3.35, head)
        balls(c, x0 + 2.35 - 0.6 * (len(left) - 1), 2.1, left)
        both(c, (x0 + 2.95, 2.1), 0.8)
        balls(c, x0 + 4.4, 2.1, right)
        say(c, x0 + 3.3, 0.65, words)
