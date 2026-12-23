"""S2, Chapter 4, fig:boa-burst-bottle. A plastic bottle that ice has burst."""

from _s2 import CM, INK, TABLE, Art, box, ground, page, person, spline, teddy

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-burst-bottle", size=(FULL, 2.7), kind="drawing",
        alt="On a table lies a tray with a clear plastic bottle that has a lid and a long split in its side. White ice stands out of the "
            "split. The grandfather holds up his hands, and Teddy looks on.")
def burst_bottle(c):
    page(c, FULL, 2.7)
    ground(c, 0.05, 0.05, 13.41, CM * 2.7 - 0.05)
    person(c, "grandfather", (2.6, 0.2), 0.66, left=(-1.75, 4.5), right=(1.75, 4.5), mood="o", look=(1.0, -0.7), legs=False)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 1.75, 0.3), TABLE, "#9A6A3A", 1.2)
    teddy(c, (11.9, 1.2), 0.62, mood="o")
    a.shape(box(4.3, 0.6, 10.2, 0.95, 0.12), "#5673A6", "#1B2C49", 1.3)
    b = Art(c, (4.6, 2.05))
    body = spline([(0.0, 0.0), (0.05, 0.9), (0.6, 1.1), (2.0, 1.15), (3.2, 1.05), (4.0, 0.42), (4.5, 0.4), (4.5, -0.4), (4.0, -0.42), (3.2, -1.05), (2.0, -1.1), (0.6, -1.1), (0.05, -0.9)])
    b.shape(body, "#FFF6D2", "#8A6A1E", 1.8)
    b.made(spline([(0.2, 0.0), (0.25, 0.8), (2.0, 1.0), (3.2, 0.9), (3.95, 0.25), (3.95, -0.25), (3.2, -0.9), (2.0, -0.97), (0.25, -0.8)]), "ice", seed=4)
    b.made(spline([(0.7, 0.75), (1.1, 1.35), (1.7, 1.75), (2.3, 1.55), (2.9, 1.3), (3.1, 0.7), (2.4, 0.45), (1.5, 0.5)]), "ice", seed=9)
    b.stroke([(0.45, 0.95), (0.7, 0.62), (1.05, 0.72), (1.35, 0.38), (1.8, 0.55), (2.2, 0.3), (2.6, 0.55), (3.0, 0.5), (3.35, 0.95)], "#8A6A1E", 2.4, soft=False)
    b.shape(box(4.45, -0.5, 5.0, 0.5, 0.08), "#D8392F", INK, 1.4)
