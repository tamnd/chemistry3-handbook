"""P8, Chapter 9: a soap dish in the morning."""

from _p8_09 import BACK, EDGE, FILL, FULL, GLASS, MAIN, OIL, OILEDGE, WATER, figure, page, smooth, tint, words


@figure("p8-09-opening-soap-dish", size=(FULL, 2.75), kind="drawing",
        alt="A flat dish from the side with a puddle of water in it. A bar of soap lies in the puddle. The upper part of the bar is "
            "hard and has sharp edges. Its lower part has become a soft slime that spreads over the bottom of the dish. Around it is "
            "thin, clear soap water.")
def dish(c):
    page(c, FULL, 2.75)
    # the puddle and the dish
    c.path([(1.55, 1.05), (11.9, 1.05), (12.35, 2.15), (1.1, 2.15)], closed=True, color=None, fill=tint(WATER, 0.76), layer=BACK)
    c.segment((1.1, 2.15), (12.35, 2.15), color=EDGE, width=1.1, layer=BACK)
    c.path([(0.55, 3.1), (1.35, 0.95), (12.1, 0.95), (12.9, 3.1)], color=GLASS, width=4.0)
    # slime, then the bar
    slime = smooth([(3.0, 1.06), (3.15, 1.45), (3.75, 1.75), (4.05, 2.35), (4.3, 2.62), (6.7, 2.72), (9.2, 2.6), (9.45, 2.25), (9.8, 1.8), (10.5, 1.5), (10.7, 1.06)])
    c.path(slime, closed=True, color=OILEDGE, width=0.8, fill=tint(OIL, 0.72), layer=FILL)
    c.rounded_rect(4.2, 2.5, 9.3, 5.0, 0.35, color=OILEDGE, width=1.4, fill=tint(OIL, 0.42), layer=MAIN)
    c.rounded_rect(4.95, 3.15, 8.55, 4.4, 0.25, color=OILEDGE, width=0.8, fill=tint(OIL, 0.5), layer=MAIN)
    words(c, 6.75, 3.78, "SOAP", colour=OILEDGE)
    # names
    words(c, 11.2, 5.7, "a hard bar", pos="left")
    c.segment((10.0, 5.45), (9.35, 4.7), color="muted", width=0.6)
    words(c, 13.1, 4.2, "a slime", pos="left")
    c.segment((11.75, 4.0), (9.75, 1.95), color="muted", width=0.6)
    words(c, 0.4, 4.2, "thin soap water", pos="right")
    c.segment((1.9, 3.95), (2.3, 1.8), color="muted", width=0.6)
    words(c, 6.7, 0.4, "Soap and water, and nothing else. Which of the three is the soap?")
