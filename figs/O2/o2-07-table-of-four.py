"""O2, Chapter 7, fig:ald-four. The four aldols of ethanal and propanal. The still twin of interactive/partner-picker."""

from _o2_07 import FULL, GIVE, TAKE, chain, figure, page, panel, say, tint

from chb.figlib.tikz import BACK

H = 3.2
WHO = [("ethanal", "C C(=O)"), ("propanal", "C C C(=O)")]
FIELD = [[("C C(O) | C C(=O)", "3-hydroxybutanal"), ("C C C(O) | C C(=O)", "3-hydroxypentanal")],
         [("C C(O) | C(C) C(=O)", "3-hydroxy-2-methylbutanal"), ("C C C(O) | C(C) C(=O)", "3-hydroxy-2-methylpentanal")]]


@figure("o2-07-table-of-four", size=(FULL, H), aspect="auto", kind="structure",
        alt="A table with two rows for the giver and two columns for the taker, each with ethanal and propanal. The four fields hold 3-hydroxybutanal with 4 carbon atoms, 3-hydroxypentanal with 5, "
            "3-hydroxy-2-methylbutanal with 5, and 3-hydroxy-2-methylpentanal with 6. When propanal gives, the product has a methyl branch.")
def four(c):
    page(c, FULL, H)
    left, wide, high = 3.0, 5.15, 2.95
    say(c, 1.45, 7.35, "taker", TAKE, "right")
    say(c, 0.25, 6.65, "giver", GIVE, "right")
    c.segment((0.2, 7.7), (2.8, 6.3), color="light", width=0.8)
    for i, (name, text) in enumerate(WHO):
        x = left + wide * i
        c.rounded_rect(x + 0.05, 6.2, x + wide - 0.05, 8.0, 0.1, color=TAKE, width=0.8, fill=tint(TAKE, 0.95), layer=BACK)
        say(c, x + 1.1, 7.1, name, TAKE)
        chain(c, text, x + 3.4, 7.1, 0.6, "taker")
        y = 6.1 - high * i
        c.rounded_rect(0.05, y - high + 0.1, left - 0.05, y, 0.1, color=GIVE, width=0.8, fill=tint(GIVE, 0.95), layer=BACK)
        say(c, 1.5, y - 0.45, name, GIVE)
        chain(c, text, 1.5, y - 1.65, 0.6, "giver")
    for i in range(2):
        for j in range(2):
            x, y = left + wide * j, 6.1 - high * i
            panel(c, x + 0.05, y - high + 0.1, x + wide - 0.05, y)
            text, name = FIELD[i][j]
            chain(c, text, x + wide / 2, y - 1.12, 0.66)
            say(c, x + wide / 2, y - 2.5, name)
