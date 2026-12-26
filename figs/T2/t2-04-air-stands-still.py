"""T2, Chapter 4, fig:mfx-air-stands-still. Air and vapour in the glass, and the two parts of the flux for each of them. The share of the vapour is drawn too large."""

from _t2 import BACK, GREY, MARK, MOLECULES, MOMENTUM, WATER, page, tint, words
from _t2_04 import crowd_of, random, rect

from chb.figlib import FULL, figure


@figure("t2-04-air-stands-still", size=(FULL, 3.0), kind="particles",
        alt="On the left a layer over water with many molecules of air and few of vapour, more vapour below and more air above. On "
            "the right arrows. For the air the walk goes down and the stream goes up, equally long, and the sum is zero. For the "
            "vapour both go up, and the sum is longer.")
def views(c):
    page(c, FULL, 3.0)
    rng = random.Random(17)
    rect(c, 0.6, 0.6, 5.0, 1.4, colour=None, fill=WATER, k=0.6, width=0, layer=BACK)
    c.path([(0.6, 6.6), (0.6, 0.6), (5.0, 0.6), (5.0, 6.6)], color=GREY, width=1.5)
    gas = lambda u, v: 0.75 + 0.25 * v                                  # noqa: E731
    crowd_of(c, rng, 0.7, 1.45, 4.9, 6.5, 80, dense=gas, colour=GREY, r=0.055, apart=0.22, ring=True)
    crowd_of(c, rng, 0.7, 1.45, 4.9, 6.5, 26, dense=lambda u, v: 1 - 0.8 * v, r=0.075, apart=0.2)
    words(c, 2.8, 1.0, "water", colour=WATER)
    words(c, 0.6, 7.05, "rings: air, dots: vapour", pos="right")
    for x, name, colour, walk, ride in ((6.6, "air", GREY, -2.0, 2.0), (10.4, "vapour", MOLECULES, 2.0, 0.9)):
        words(c, x + 1.1, 7.05, name, colour=colour)
        y0 = 4.0 if walk < 0 else 2.3
        c.segment((x - 0.4, y0), (x + 2.6, y0), color=tint(GREY, 0.5), width=0.6, dash="dashed")
        c.arrow((x, y0), (x, y0 + walk), color=colour, width=2.2)
        c.arrow((x + 1.1, y0), (x + 1.1, y0 + ride), color=MOMENTUM, width=2.2)
        if walk < 0:
            c.circle((x + 2.2, y0), 0.12, color="ink", width=1.4, fill="#FFFFFF", layer=MARK)
        else:
            c.arrow((x + 2.2, y0), (x + 2.2, y0 + walk + ride), color="ink", width=2.6)
        for i, w in enumerate(("walks", "carried", "sum")):
            words(c, x + 1.1 * i, 1.35, w, colour=(colour, MOMENTUM, "ink")[i])
    words(c, 6.2, 0.6, "a drawing: the share of the vapour is too large", pos="right", colour="mutedtext")
