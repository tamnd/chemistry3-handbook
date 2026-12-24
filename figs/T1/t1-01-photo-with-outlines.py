"""T1, Chapter 1. A sugar mill from the air, with outlines round five things that can be seen from outside, and a question for each."""

from chb.figlib import FULL, LABEL, figure, photo

COLOURS = "real"
INK = "#FFB000"
THINGS = [
    ([(12, 690), (1342, 690), (1342, 800), (12, 800)], (60, 640), "Rail cars. Full or empty? Which way do they go?"),
    ([(262, 240), (872, 240), (872, 440), (262, 440)], (310, 190), "Round tanks. What waits in them, and for what?"),
    ([(935, 170), (1006, 170), (1006, 350), (935, 350)], (970, 120), "Two chimneys. What goes out here?"),
    ([(884, 600), (884, 370), (1016, 370), (1016, 130), (1590, 130), (1590, 600)], (1540, 85), "Halls. What comes in, and what goes out?"),
    ([(1715, 115), (2215, 115), (2215, 455), (1715, 455)], (1765, 65), "A large round roof. What is so dry that it needs one?"),
]


@figure("t1-01-photo-with-outlines", size=(FULL, 3.3), kind="photograph",
        alt="A sugar mill from the air in grey tones. Five outlines have numbers: a long row of rail cars, two round tanks, two thin chimneys, a group of halls, and a store with a large round roof. Under the picture stands a question for each number.")
def way(c):
    p = photo.show(c, photo.read("photos/sugar-mill-bryant"), width=13.4)
    for k, (line, at, ask) in enumerate(THINGS, 1):
        pts = [p.p(q) for q in line]
        c.path(pts, closed=True, color="white", width=2.6)
        c.path(pts, closed=True, color=INK, width=1.4)
        x, y = p.p(at)
        c.circle((x, y), 0.21, color="ink", width=0.7, fill=INK, layer=LABEL)
        c.label((x, y), str(k), pos="center", math=False, gap=0)
        y = -5.35 - 0.44 * k
        c.text((0.1, y), str(k), pos="right")
        c.text((0.5, y), ask, pos="right")
