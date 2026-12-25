"""O3, Chapter 3: lab two forks."""

from _o3_03_draw import FULL, page, BACK, GREY, np, way, words, figure


@figure("o3-03-lab-two-forks", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="Three pictures of the lab. 1, from above: a star of six lines 8 centimetres long, a coin of clay 3 centimetres "
            "wide in the middle, and three sticks along every second line that reach 5.5 centimetres from the middle. 2, from "
            "the side: a tower of two forks with two corks between them, 10.5 centimetres from stick to stick. 3, from above: "
            "the upper teeth above the lower ones, and the upper teeth in the gaps.")
def lab_two_forks(c):
    page(c, FULL, 3.2)
    clay, wood, cork = "#7C8CA6", "#C08A4E", "#D2B48C"
    def star(x, y, s, turns, reach=5.5):
        for k in range(6):
            c.segment((x, y), np.array([x, y]) + 8 * s * way(60 * k), color=GREY, width=0.6, dash="dashed", layer=BACK)
        for turn, ink, lay in turns:
            for k in range(3):
                u = way(turn + 120 * k)
                c.segment(np.array([x, y]), np.array([x, y]) + reach * s * u, color=ink, width=3.2, layer=lay)
        c.circle((x, y), 1.5 * s, fill=clay, color="ink", width=0.7, layer=3)
    words(c, 0.2, 7.7, "1  the star, from above", pos="right")
    star(2.35, 4.6, 0.27, ((0, wood, 2),))
    c.arrow((2.95, 4.6), (2.95, 4.6 + 5.5 * 0.27), color="ink", width=0.7, both=True)
    words(c, 3.05, 5.75, "5.5", pos="right")
    words(c, 2.35, 1.6, "line 8, coin 3 wide", "mutedtext")
    words(c, 5.35, 7.7, "2  the tower, from the side", pos="right")
    s, x, y = 0.36, 7.1, 1.75
    c.segment((5.0, y), (9.2, y), color="ink", width=1.0)
    for h, u, ink in ((0.0, (-1, 0.5), wood), (10.5, (1, -0.5), "#8C5A22")):
        z = y + s * (h + 0.75)
        for v in u:
            c.segment((x, z), (x + s * 5.5 * v, z), color=ink, width=3.2, layer=1)
        c.rounded_rect(x - 1.5 * s, z - 0.75 * s, x + 1.5 * s, z + 0.75 * s, 0.05, fill=clay, color="ink", width=0.7, layer=3)
    for h in (1.5, 6.0):
        c.rounded_rect(x - 1.1 * s, y + s * h, x + 1.1 * s, y + s * (h + 4.5), 0.04, fill=cork, color="#8A6A2B", width=0.7, layer=2)
    c.arrow((x + 2.3, y + 0.75 * s), (x + 2.3, y + 11.25 * s), color="ink", width=0.7, both=True)
    words(c, x + 2.4, y + 6 * s, "10.5", pos="right")
    words(c, 7.1, 1.2, "2 corks between the forks", "mutedtext")
    words(c, 10.35, 7.7, "3  two positions", pos="right")
    for y, turn, name in ((5.65, 0, "above each other"), (2.35, 60, "in the gaps")):
        star(11.8, y, 0.17, ((0, wood, 1), (turn, "#8C5A22", 2)) if turn else ((0, "#8C5A22", 2),))
        words(c, 11.8, y - 1.68, name, "mutedtext")
    words(c, 6.8, 0.35, "all lengths in cm; dark sticks: the upper fork", "mutedtext")
