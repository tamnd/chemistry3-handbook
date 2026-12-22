"""F1, Chapter 8, fig:vec-along-the-bond. Hydrogen peroxide while the eye moves to the end of the O-O bond."""

from _f1_08 import CHAIN, SECOND, Stage

from chb.figlib import FULL, figure


@figure("f1-08-along-the-bond", size=(FULL, 2.0), panels=3, kind="molecule-3d",
        alt="Hydrogen peroxide from the side, half turned, and from the end of the O-O bond. From the end one oxygen covers the other "
            "one, and the two O-H bonds make an angle of 113.7 degrees.")
def along_the_bond(*panels):
    for c, turn, words in zip(panels, (0, 50, 90), ("from the side", "on the way", "along the bond"), strict=True):
        s = Stage(c, turn=turn, tilt=0, scale=1.25)
        for k in range(3):
            s.line(CHAIN[k], CHAIN[k + 1], color="ink", width=2.4)
        for k, (p, sym) in enumerate(zip(CHAIN, "HOOH", strict=True)):
            s.ball(p, sym, 0.24 if sym == "H" else 0.32, lift=0.3, letter=not (turn == 90 and k == 1))
        s.show()
        if turn == 90:
            assert abs(s.at(CHAIN[1])[0] - s.at(CHAIN[2])[0]) < 1e-9
            c.angle((0, 0), s.at(CHAIN[0]), s.at(CHAIN[3]), "113.7°", r=25, color=SECOND)
        c.view(-2.0, 2.0, -0.6, 1.2)
        c.caption = words
