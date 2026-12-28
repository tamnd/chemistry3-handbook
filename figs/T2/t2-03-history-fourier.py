"""T2, Chapter 3, fig:cdc-history-fourier. The metal ring with thermometers at equal distances, after the words of Fourier's book."""

from _t2_03 import FILL, FULL, GREY, HEAT, STEEL, degrees, figure, math, page, thermometer, tint, under, words


@figure("t2-03-history-fourier", size=(FULL, 3.1), kind="drawing",
        alt="A metal ring seen a little from above. Two flames of small lamps stand under one side of it. Eight thermometers stand on the ring at equal distances, with a high "
            "thread near the flames and a low one on the far side.")
def views(c):
    page(c, FULL, 3.1)
    mx, my, a, b = 5.2, 2.9, 4.1, 1.35
    ring = lambda t, k=1.0: (mx + k * a * math.cos(t), my + k * b * math.sin(t))              # noqa: E731
    c.path([ring(i / 60 * 2 * math.pi) for i in range(64)], color=STEEL, width=8.0, smooth=True)
    c.path([ring(i / 60 * 2 * math.pi) for i in range(64)], color=tint(STEEL, 0.6), width=5.0, smooth=True, layer=FILL)
    for i in range(8):
        t = math.radians(10 + 45 * i)
        x, y = ring(t)
        far = abs((math.degrees(t) - 257 + 180) % 360 - 180) / 180
        thermometer(c, x, y + 0.05, 2.35, 0.25 + 0.6 * math.exp(-2.2 * far), r=0.13)
    for deg in (249, 266):
        x, y = ring(math.radians(deg))
        drop = [(x + 0.3 * math.sin(k * math.pi / 20) * math.sin(k * math.pi / 40) ** 2, y - 0.62 + 0.42 * math.cos(k * math.pi / 20)) for k in range(41)]
        c.path([*drop, drop[0]], fill="#E9A23B", color="#B8640B", width=0.9)
    words(c, 0.4, 0.75, ["heated", "here"], pos="right", colour=HEAT)
    c.segment((1.6, 0.75), (3.4, 0.95), color=GREY, width=0.6)
    words(c, 9.9, 6.7, "Joseph Fourier", pos="right")
    words(c, 9.9, 6.2, "paper 1807, book 1822", pos="right", colour="mutedtext")
    words(c, 9.9, 4.9, ["thermometers at", "equal distances"], pos="right")
    words(c, 9.9, 3.2, ["The readings of", "three neighbours", "must fit together."], pos="right", colour="mutedtext")
    words(c, 13.2, 0.3, "drawn after the words of his book", pos="left", colour="mutedtext")
