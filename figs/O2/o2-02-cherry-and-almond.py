"""O2, Chapter 2, fig:add-cherry. Two rooms of a plant tissue, in words and boxes only. On purpose there is no formula, no name of a substance to take out, no
amount and no way to make the poison free outside the plant."""

from _o2_02 import CENTRE, FULL, GREY, OLD, WRONG, card, figure, page, say, tint

H = 2.8


@figure("o2-02-cherry-and-almond", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a whole leaf as two rooms with a wall between them. One room has the molecule with the sugar as a coat, and the other one has the enzyme. Right: after a bite the wall is "
            "broken. The enzyme takes the sugar off, and the poison is free. Below stands: not eaten, not ground, not a remedy.")
def cherry(c):
    page(c, FULL, H)
    leaf = "#4D7C0F"
    for x0, head, broken in ((0.05, "the whole leaf", False), (6.95, "after a bite", True)):
        x1, m = x0 + 6.45, x0 + 3.3
        card(c, x0, 1.0, x1, 6.35, leaf, fill=tint(leaf, 0.93), width=1.6, r=0.3)
        say(c, m, 6.75, head)
        gap = ((1.0, 2.1), (2.6, 3.2), (4.7, 5.2), (5.7, 6.35)) if broken else ((1.0, 6.35),)
        for a, b in gap:
            c.segment((m, a), (m, b), color=leaf, width=2.6)
        card(c, x0 + 0.35, 3.05, x0 + 2.75, 4.85, CENTRE)
        if broken:
            say(c, x0 + 1.55, 4.15, "the poison", "is free", colour=WRONG)
            card(c, x0 + 4.0, 4.55, x0 + 6.1, 5.35, OLD)
            say(c, x0 + 5.05, 4.95, "the sugar", colour=OLD)
            card(c, x0 + 4.0, 2.55, x0 + 6.1, 3.35, GREY)
            say(c, x0 + 5.05, 2.95, "the enzyme")
            c.arrow((x0 + 3.95, 3.2), (x0 + 2.85, 3.65), width=1.0)
            c.arrow((x0 + 2.85, 4.3), (x0 + 3.95, 4.85), color=OLD, width=1.0)
        else:
            say(c, x0 + 1.55, 4.15, "a molecule that", "holds a poison")
            c.rounded_rect(x0 + 0.75, 4.85, x0 + 2.35, 5.5, 0.12, color=OLD, width=1.2, fill=tint(OLD, 0.85))
            say(c, x0 + 1.55, 5.17, "sugar", colour=OLD)
            say(c, x0 + 1.55, 2.4, "room 1", colour="mutedtext")
            card(c, x0 + 3.85, 3.55, x0 + 5.95, 4.35, GREY)
            say(c, x0 + 4.9, 3.95, "the enzyme")
            say(c, x0 + 4.9, 2.4, "room 2", colour="mutedtext")
    say(c, 6.73, 0.45, "Kernels and bitter almonds: not eaten, not ground, not a remedy.", colour=WRONG)
