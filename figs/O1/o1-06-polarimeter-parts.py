"""O1, Chapter 6, fig:mir-polarimeter. The parts of a polarimeter, with the swing of the light before and behind the tube and a scale
that is read at the second film."""

from _o1_06 import FILM, LIGHT, SUGAR, dial, eye, grey, lamp, page, polar, side_film, sweep, tint, tube, words

from chb.figlib import FULL, figure

COLOURS = "real"
TURN = SUGAR * 1.0 * 0.50                                # degrees: the syrup of the chapter in a tube of 10 cm


@figure("o1-06-polarimeter-parts", size=(FULL, 2.45), aspect="auto", kind="apparatus",
        alt="From left to right: a lamp, a first film, a tube with sugar water, a second film in a round scale, and an eye that looks back to the "
            "lamp. A dial before the tube has an upright arrow. The dial behind the tube has the arrow turned with the clock by 33 degrees, "
            "and the scale of the second film shows this angle.")
def parts(c):
    page(c, FULL, 2.45)
    y = 4.35
    c.segment((1.2, y), (12.3, y), color=tint(LIGHT, 0.45), width=2.6)
    lamp(c, 0.8, y)
    side_film(c, 2.6, y, 0.8)
    tube(c, 4.2, 8.1, y)
    side_film(c, 9.7, y, 0.8)
    eye(c, 12.65, y)
    for x, text in ((0.8, "lamp"), (2.6, "first film"), (6.15, "tube with sugar water"), (9.7, "second film"), (12.5, "eye")):
        words(c, x, 5.65, text)
    assert abs(TURN - 33.25) < 1e-9
    for x, angle, text in ((3.4, 0, "upright"), (8.9, TURN, "turned")):
        dial(c, x, 2.0, angle, r=0.55, ghost=0 if angle else None)
        c.segment((x, 2.6), (x, y - 0.06), color="light", width=0.8, dash="dashed", layer=0)
        grey(c, x, 1.1, text)
    x0, y0, r = 11.4, 1.75, 1.05                          # the scale from the side of the eye
    c.segment((10.0, y - 0.75), (11.05, y0 + r + 0.05), color="light", width=0.8, dash="dashed", layer=0)
    c.circle((x0, y0), r, n=80, fill="white", color="ink", width=1.0)
    c.circle((x0, y0), 0.62, n=60, fill=tint(FILM, 0.78), color=FILM, width=0.8)
    for k in range(0, 360, 10):
        a, b = polar(90 - k, r), polar(90 - k, r - (0.2 if k % 30 == 0 else 0.11))
        c.segment((x0 + a[0], y0 + a[1]), (x0 + b[0], y0 + b[1]), color="ink", width=0.7)
    a = polar(90 - TURN, 0.9 * r)
    c.segment((x0, y0), (x0 + a[0], y0 + a[1]), color=LIGHT, width=2.0)
    sweep(c, x0, y0, 1.24, 0, TURN)
    words(c, x0 + 0.95, y0 + 1.36, "+33°", LIGHT)
    grey(c, x0, 0.3, "the scale, from the eye")
