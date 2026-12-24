"""P6, Chapter 6, fig:oph-averages. Two ways to put two gases together, at 100 K."""

from _p6_06 import EVEN, FACTOR, FULL, GREY, ODD, SMALL, STORE, arrow, card, even, follows, mixed, odd, page, words

from chb.figlib import figure


@figure("p6-06-mix-heats-not-sums", size=(FULL, 3.2), kind="drawing",
        alt="Two rows at 100 kelvin. Upper row, the gas that stays: heat of para 0.738, heat of ortho 0.033, a quarter and three quarters "
            "make 0.210. Lower row, the gas that follows: the sums 1.030 and 3 times 0.544 make one sum 2.663, and its heat is "
            "0.885.")
def f(c):
    page(c, FULL, 3.2)
    a, b = even(100)[0], odd(100)[0]
    assert (f"{even(100)[2]:.3f}", f"{odd(100)[2]:.3f}", f"{mixed(100):.3f}", f"{follows(100):.3f}") == ("0.738", "0.033", "0.210", "0.885")
    for y, name, color in ((7.55, "first the heats, then the mean: a gas that stays", STORE),
                           (3.6, "first one sum, then its heat: a gas that follows", FACTOR)):
        words(c, 0.4, y, name, pos="right", color=color)
    rows = ((6.35, 5.05, 5.7, [r"para: $0.738\,R$"], [r"ortho: $0.033\,R$"], r"$\frac14$ and $\frac34$", [r"$0.210\,R$"], STORE),
            (2.4, 1.1, 1.75, [rf"$q_\mathrm{{even}}={a:.3f}$"], [rf"$q_\mathrm{{odd}}={b:.3f}$"], "one sum", [r"$0.885\,R$"], FACTOR))
    for y1, y2, y, up, down, joint, end, color in rows:
        card(c, 0.4, y1 - 0.45, 4.0, y1 + 0.45, up, color=EVEN)
        card(c, 0.4, y2 - 0.45, 4.0, y2 + 0.45, down, color=ODD)
        for z in (y1, y2):
            arrow(c, (4.1, z), (5.2, y + 0.15 * (z - y) / 0.65), color=color)
        if color == STORE:
            card(c, 5.35, y - 0.55, 8.6, y + 0.55, joint, color=color)
        else:
            card(c, 5.35, y - 0.55, 8.6, y + 0.55, [rf"$q_\mathrm{{even}}+3q_\mathrm{{odd}}$", f"$= {a + 3 * b:.3f}$"], color=color)
        arrow(c, (8.7, y), (10.0, y), color=color)
        card(c, 10.15, y - 0.45, 12.9, y + 0.45, end, color=color, width=1.6)
    words(c, 9.35, 2.1, "slope", size=SMALL, color=GREY)
    c.segment((0.4, 4.15), (13.0, 4.15), color=GREY, width=0.5)
