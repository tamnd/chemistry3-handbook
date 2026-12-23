"""Q1, Chapter 6, fig:spi-check-stone. A finger of a hand on a table, and the place of the touch enlarged: full clouds that hardly overlap."""

from _q1_06 import BACK, GREY, INK, SQUARE, WALL, math, np, nucleus, page, text, tint

from chb.figlib import figure

W, H = 4.4, 2.35


@figure("q1-06-check-stone", size=(W, H), kind="drawing",
        alt="Left a finger presses on a table top. A small circle marks the place of the touch, and lines lead to a large circle. In it are two rows of round clouds with nuclei, the row of the finger above and the row of the table below. They touch at their edges.")
def stone(c):
    page(c, W, H)
    c.path([(0.2, 1.35), (5.2, 1.35), (5.2, 2.25), (0.2, 2.25)], closed=True, color=INK, fill=tint(WALL, 0.7), width=1.0)
    text(c, 2.7, 1.8, "table", INK)
    tip = [(2.2, 5.3), (2.2, 2.9)] + [(2.75 - 0.55 * math.cos(t), 2.8 - 0.55 * math.sin(t)) for t in np.linspace(0, math.pi, 24)] + [(3.3, 2.9), (3.3, 5.3)]
    c.path(tip, color=INK, fill="#F3E3D3", width=1.0)
    text(c, 2.75, 3.9, "finger", INK)
    c.arrow((1.6, 4.9), (1.6, 3.6), color=INK, width=1.6)
    text(c, 1.45, 4.3, "press", INK, "left", gap=2)
    c.circle((2.75, 2.25), 0.2, n=40, color=INK, width=1.0)
    x, y, r = 8.4, 3.0, 2.45
    c.segment((2.86, 2.42), (x - 1.35, y + 2.04), color=GREY, width=0.6)
    c.segment((2.86, 2.08), (x - 1.35, y - 2.04), color=GREY, width=0.6)
    for row, s in ((1, 1), (-1, -1)):
        for i in (-1, 0, 1):
            px, py = x + 1.3 * i, y + s * 0.62
            for j in range(6):
                c.circle((px, py), 0.66 * (1 - j / 6), n=50, color=None, fill=tint(SQUARE if s > 0 else WALL, 0.85 - 0.1 * j), layer=BACK)
            c.circle((px, py), 0.66, n=50, color=SQUARE if s > 0 else WALL, width=0.8, dash="solid" if s > 0 else "dashed")
            nucleus(c, px, py, 0.07, words="")
    c.circle((x, y), r, n=100, color=INK, width=1.2)
    text(c, x, y + 1.65, "finger", SQUARE)
    text(c, x, y - 1.65, "table", INK)
