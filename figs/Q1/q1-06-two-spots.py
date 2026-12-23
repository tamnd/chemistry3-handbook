"""Q1, Chapter 6, fig:spi-two-spots. The experiment of Stern and Gerlach from the side: oven, slit, uneven field, plate with two spots."""

from _q1_06 import BACK, FULL, GREY, INK, KINETIC, SQUARE, WALL, beam, np, page, text, tint

from chb.figlib import figure

H = 2.5


@figure("q1-06-two-spots", size=(FULL, H), kind="apparatus",
        alt="From left to right an oven, a slit, the two poles of a magnet and a plate. The upper pole is a wedge, the lower one is flat with a groove. "
            "One beam of atoms enters between the poles, and two beams leave. The plate on the right, turned to the reader, has two spots with nothing between.")
def spots(c):
    page(c, FULL, H)
    y = 3.35
    c.rounded_rect(0.35, y - 0.65, 1.75, y + 0.65, 0.12, color=INK, fill=tint(KINETIC, 0.8), width=1.0)
    text(c, 1.05, y, "oven", INK)
    for s in (1, -1):
        c.path([(2.55, y + s * 0.09), (2.7, y + s * 0.09), (2.7, y + s * 0.85), (2.55, y + s * 0.85)], closed=True, color=None, fill=INK)
    text(c, 2.62, y - 0.85, "slit", INK, "below", gap=3)
    c.path([(3.9, y + 0.65), (7.5, y + 0.65), (7.5, y + 1.95), (3.9, y + 1.95)], closed=True, color=INK, fill=tint(WALL, 0.7), width=1.0)
    c.path([(3.9, y - 0.65), (7.5, y - 0.65), (7.5, y - 1.95), (3.9, y - 1.95)], closed=True, color=INK, fill=tint(WALL, 0.7), width=1.0)
    text(c, 5.7, y + 1.45, "edge: strong field", INK)
    text(c, 5.7, y - 1.45, "flat: weak field", INK)
    for x in np.linspace(4.2, 7.2, 13):                              # the lines of the field, close together at the edge
        c.segment((x, y - 0.65), (5.7 + 0.62 * (x - 5.7), y + 0.65), color=tint(GREY, 0.45), width=0.5, layer=BACK)
    c.path([(1.75, y), (4.0, y)], color=SQUARE, width=1.8)
    for s in (1, -1):
        way = [(4.0 + 3.5 * t, y + s * 0.38 * t * t) for t in np.linspace(0, 1, 30)]
        c.path(way, color=SQUARE, width=1.6)
        beam(c, way[-1], (10.1, way[-1][1] + s * 0.38 * 2 * 2.6 / 3.5))
    c.path([(10.25, y - 1.75), (10.4, y - 1.75), (10.4, y + 1.75), (10.25, y + 1.75)], closed=True, color=INK, fill=tint(GREY, 0.7), width=0.8)
    text(c, 10.32, y - 1.75, "plate", INK, "below", gap=3)
    c.rounded_rect(11.15, y - 1.75, 13.05, y + 1.75, 0.08, color=INK, fill="white", width=0.9)
    for s in (1, -1):
        c.path([(12.1 + 0.6 * np.cos(a), y + s * 0.95 + 0.14 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 50)], closed=True, color=None, fill=SQUARE)
    text(c, 12.1, y, "nothing", INK)
    text(c, 12.1, y + 1.75, "seen from the magnet", INK, "above", gap=3)
