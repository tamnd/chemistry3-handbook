"""P4, Chapter 15, fig:clo-change-one. The jars and the two rows: what is the same and what changes."""

from _p4_15 import FORMED, FULL, USED, beaker, card, lines, page, tint

from chb.figlib import figure


@figure("p4-15-change-one-thing",
        size=(FULL, 2.6),
        aspect="auto",
        kind="drawing",
        alt="Three jars on the left: jar A for all glasses, starch water for all, and two jars of peroxide, strong and thin. Arrows"
        " lead to two rows of four glasses. Every glass gets 7.5 millilitres of A and 4.5 millilitres of starch water. The "
        "upper row gets 3.0 millilitres of strong peroxide, the lower row 3.0 millilitres of thin peroxide.")
def change_one_thing(c):
    page(c, FULL, 2.6)
    for y, words, col, vol in ((4.35, "strong", USED, 0.25), (1.35, "thin", USED, 0.8)):
        beaker(c, 0.95, y - 0.55, 1.2, 1.35, fill=tint(col, vol))
        c.text((0.95, y - 0.95), words, pos="center", color=col)
        c.path([(1.75, y), (3.55, y)], color=col, width=1.4, arrow="->")
        c.text((2.6, y + 0.35), "3.0 mL", pos="center", color=col)
        for i in range(4):
            beaker(c, 4.3 + 1.15 * i, y - 0.5, 0.85, 1.0, fill=tint(FORMED, 0.88))
    card(c, 9.3, 1.9, 13.3, 4.4, "muted", tint("ink", 0.97))
    lines(c, 9.6, 3.95, "The same for all:", "7.5 mL out of jar A,", "4.5 mL starch water,", "the room, the minute", step=0.55)
    for y0, y1 in ((3.9, 4.35), (2.4, 1.75)):
        c.path([(9.2, y0), (8.45, y1)], color="muted", width=1.0, arrow="->")
    c.path([(6.05, 3.55), (6.05, 2.2)], color="muted", width=0.8, arrow="<->")
    c.text((6.2, 2.87), "a pair starts together", pos="right", gap=2, color="muted")
    c.text((9.3, 5.4), "changed: the peroxide", pos="right", gap=0, color=USED)
    c.text((9.3, 0.9), "five times less", pos="right", gap=0, color=USED)
