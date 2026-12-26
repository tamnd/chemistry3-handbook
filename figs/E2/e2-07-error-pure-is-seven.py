"""E2, Chapter 7: pure water without air has pH 7, and the same water in an open glass has pH 5.6."""

from _e2_07 import AIR, BLUE, FINE, FULL, INK, STUFF, figure, gas, page, tint, tumbler, words

H = 2.6


@figure("e2-07-error-pure-is-seven", size=(FULL, H), kind="drawing",
        alt="Left a bottle that is full to its stopper with pure water, marked pH 7.0. Right an open glass with the same water, and molecules of carbon dioxide go into it from the air, marked pH 5.6. Between them an arrow with the words: an hour or a day in fresh air.")
def draw(c):
    page(c, FULL, H)
    c.polygon([(1.0, 1.2), (3.2, 1.2), (3.2, 3.6), (2.45, 4.35), (2.45, 5.2), (1.75, 5.2), (1.75, 4.35), (1.0, 3.6)], fill=tint(BLUE, 0.5), color=INK, width=1.6)
    c.polygon([(1.7, 4.95), (2.5, 4.95), (2.6, 5.55), (1.6, 5.55)], fill="#B08968", color=INK, width=1.0)
    words(c, 2.1, 2.45, r"\large pH 7.0")
    words(c, 2.1, 0.7, "pure, and shut off")
    words(c, 2.1, 0.28, "from all air", )
    c.arrow((4.15, 2.6), (6.75, 2.6), width=2.2)
    words(c, 5.45, 3.05, "stands open")
    words(c, 5.45, 2.15, "in fresh air")
    tumbler(c, 9.0, 1.2, 2.7, 3.1, 0.8)
    words(c, 9.0, 2.2, r"\large pH 5.6", STUFF)
    for x, y, a in ((7.7, 5.6, 25), (8.95, 5.15, 80), (10.5, 5.75, -20), (11.6, 4.6, 50), (6.7, 4.7, -45)):
        gas(c, x, y, r=0.16, turn=a)
    c.arrow((8.2, 5.3), (8.55, 4.05), color=AIR, width=1.7)
    c.arrow((10.1, 5.4), (9.55, 4.05), color=AIR, width=1.7)
    gas(c, 8.35, 3.15, r=0.14, turn=10)
    gas(c, 9.75, 3.05, "HCO3-", r=0.14)
    words(c, 9.0, 0.7, "the same water,")
    words(c, 9.0, 0.28, "with nothing but air in it")
    words(c, 11.35, 5.75, "CO₂ of the air", AIR, pos="right", size=FINE)
