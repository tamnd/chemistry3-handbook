"""O2, Chapter 2, fig:add-coat-stands. What a ketone does with four partners, and what its acetal does. A table of ideas and no list of things to try."""

from _o2_02 import CENTRE, FULL, OUT, both, card, figure, move, page, ring, say, sk, tint

H = 3.1


@figure("o2-02-what-the-coat-stands", size=(FULL, H), aspect="auto", kind="structure",
        alt="A table with a ketone in one column and its acetal in the next one. A hydroxide ion: the ketone does move A in both directions, the acetal does nothing. A mild hydride: the "
            "ketone does move A, the acetal does nothing. A strong hydride: the same. An acid with water, the last line, in colour: the ketone does move A in both directions, and "
            "the acetal opens by the moves L, A and L.")
def stands(c):
    page(c, FULL, H)
    xk, xa = 6.0, 10.8
    sk(c, "cyclohexanone", xk, 6.85, bond=0.62, turn=90)
    sk(c, "cyclohexanone-ring-acetal", xa, 6.85, bond=0.62, turn=90)
    rows = (("a hydroxide ion", 2, ""), ("a mild hydride", 1, ""), ("a strong hydride", 1, ""), ("an acid with water", 2, "LAL"))
    for k, (name, ways, opens) in enumerate(rows):
        y = 4.75 - 1.18 * k
        card(c, 0.05, y - 0.52, 13.4, y + 0.52, OUT if opens else "#C5CBD3", fill=tint(OUT, 0.9) if opens else "white", width=1.4 if opens else 0.8)
        say(c, 0.35, y, name, pos="right")
        move(c, "A", xk - 0.85, y)
        say(c, xk - 0.45, y, "both ways" if ways == 2 else "one way", pos="right")
        if opens:
            for i, t in enumerate(opens):
                move(c, t, xa - 1.3 + 0.6 * i, y)
            say(c, xa + 0.35, y, "it opens", pos="right", colour=OUT)
        else:
            say(c, xa, y, "nothing", colour=CENTRE)
    say(c, 0.35, 6.85, "What comes near?", pos="right", colour="mutedtext")
