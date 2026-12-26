"""A3, Chapter 9, fig:clm-late. Floating and resting minutes of three substances."""

from _a3_09 import FIRST, GREY, SECOND, STREAM, model, page, plot, spot, tint, words
from chb.figlib import FULL, figure

H = 2.6


@figure("a3-09-late-because-it-rests", size=(FULL, H), kind="graph",
        alt="Three bars against the time. The hump floats for 1.5 minutes and rests for none. The first substance floats for 1.5 and rests for 1.5 "
            "minutes. The second one floats for 1.5 and rests for 4.5 minutes.")
def draw(c):
    page(c, FULL, H)
    f = plot(c, (3.2, 1.35, 12.9, 5.7), (0, 6.6), (0, 3), range(7), x="minutes in the tube", grid=False)
    for k, (name, t, ink) in enumerate((("hump", 1.5, GREY), ("first peak", 3.0, SECOND), ("second peak", 6.0, FIRST))):
        y = 2.5 - k
        (x0, a), (x1, b), (x2, _) = spot(f, 0, y - 0.28), spot(f, 1.5, y + 0.28), spot(f, t, y)
        c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=tint(STREAM, 0.35), color=STREAM, width=0.9)
        if t > 1.5:
            c.polygon([(x1, a), (x2, a), (x2, b), (x1, b)], fill=tint(ink, 0.8), color=ink, width=1.1)
            words(c, (x1 + x2) / 2, (a + b) / 2, f"rests for {t - 1.5:.1f}", ink)
        words(c, 3.0, (a + b) / 2, name, ink if ink != GREY else "mutedtext", "left")
    c.segment(spot(f, 1.5, 0), spot(f, 1.5, 3.0), color="ink", width=0.9, dash="dashed")
    words(c, spot(f, 0.75, 0)[0], 6.1, "all float for 1.5", STREAM)
    model(c, 12.9, 6.1)
