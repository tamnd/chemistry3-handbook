"""Q2, Chapter 6, fig:ens-check-sign. Check question: three reactions, which sign."""

from _q2_06 import FULL, GREY, SMALL, figure, gauche, page, solid, words

H = 2.9


@figure("q2-06-check-sign-of-seven", size=(FULL, H), kind="drawing",
        alt="Three reactions. A: the straight butane molecule turns into the bent one. B: two water molecules become a pair. C: ethane gives ethene and hydrogen. Behind each stands an empty line for the change from 1 bar to 1 mole per litre.")
def f(c):
    page(c, H)
    for y, s in ((6.0, "A"), (3.85, "B"), (1.7, "C")):
        words(c, 0.4, y, s)
        c.arrow((5.1, y), (6.3, y), width=1.5)
        words(c, 12.0, y, r"$\ldots\ldots$ kJ/mol")
    solid(c, "butane", 2.9, 6.0, scale=0.5, turn=8, tilt=20)
    solid(c, "butane", 8.4, 6.0, scale=0.5, turn=8, tilt=20, xyz=gauche())
    solid(c, "water", 2.0, 3.85, scale=0.6, turn=20, tilt=15)
    words(c, 2.9, 3.85, "+")
    solid(c, "water", 3.8, 3.85, scale=0.6, turn=-20, tilt=15)
    solid(c, "water", 7.7, 3.85, scale=0.6, turn=20, tilt=15)
    solid(c, "water", 9.35, 3.75, scale=0.6, turn=-20, tilt=15)
    c.segment((8.3, 3.7), (9.0, 3.8), dash="dotted", width=1.3, color=GREY)
    solid(c, "ethane", 2.9, 1.7, scale=0.6, turn=20, tilt=15)
    solid(c, "ethene", 7.7, 1.7, scale=0.6, turn=20, tilt=25)
    words(c, 8.95, 1.7, "+")
    solid(c, "hydrogen", 9.6, 1.7, scale=0.6)
    words(c, 6.73, 0.35, "from 1 bar to 1 mol/L at 298.15 K", size=SMALL, color=GREY)
