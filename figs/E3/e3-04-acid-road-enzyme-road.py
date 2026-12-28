"""E3, Chapter 4, fig:egg-two-roads. Acid lays the hair flat, an enzyme cuts it off. Both roads end in a net of balls."""

from _e3_04 import DARK, FULL, GREY, card, figure, lines, math, micelle, page, way, words

NET = [(0.0, 0.55), (0.62, 0.7), (1.15, 1.03), (1.75, 1.2), (2.35, 1.05), (2.95, 1.25), (0.95, 0.42), (1.3, -0.12), (1.0, -0.65), (1.55, -0.95), (2.15, -0.8), (2.6, -0.38), (2.55, 0.42), (0.4, -0.75), (-0.05, -0.35)]


@figure("e3-04-acid-road-enzyme-road", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two rows. Above, acid: balls with hair and minus signs become balls with flat hair and no charge, and then stick together "
            "to a net. Below, an enzyme: balls with hair and minus signs lose their hair, which floats away as short pieces, and then "
            "stick together to a net.")
def roads(c):
    page(c, FULL, 3.1)
    for k, (y, name, hair, after) in enumerate(((5.7, ("acid",), "flat", ("no charge,", "hair lies flat")), (2.0, ("enzyme",), "cut", ("hair", "cut off")))):
        card(c, 0.15, y - 1.8, 13.3, y + 1.75, color=GREY)
        for u, v in ((1.05, 0.5), (2.55, 0.75), (1.75, -0.7)):
            micelle(c, u, y + v, 0.42, "up", 16, 0.17, charge=True)
        way(c, (3.4, y), (4.9, y))
        words(c, 4.1, y + 0.4, name[0])
        for u, v in ((5.65, 0.6), (7.0, 0.75), (6.3, -0.4)):
            micelle(c, u, y + v, 0.42, hair, 16)
        if hair == "cut":
            for u, v, a in ((5.3, -0.45, 0.4), (6.35, 0.45, 1.2), (7.4, -0.15, 2.4), (5.55, -0.15, 2.0), (6.9, -0.55, 0.2), (7.55, 0.3, 1.0)):
                c.segment((u - 0.09 * math.cos(a), y + v - 0.09 * math.sin(a)), (u + 0.09 * math.cos(a), y + v + 0.09 * math.sin(a)), color=DARK, width=1.4)
        lines(c, 6.35, y - 1.05, after, step=0.42, pos="center")
        way(c, (8.0, y), (9.2, y))
        for u, v in NET:
            micelle(c, 9.95 + u * 0.97, y - 0.05 + v * 0.97, 0.31, hair, 12)
    assert all(min(math.dist(p, q) for q in NET if q != p) < 0.72 for p in NET)
