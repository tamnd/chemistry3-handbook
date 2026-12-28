from _p8_04 import ATTRACT, EDGE, FULL, GREY, SEAT, figure, page, pool, smooth, soap, words

COLOURS = "real"


@figure("p8-04-surface-runs", size=(FULL, 2.45), kind="drawing",
        alt="Water from the side, with soap at the top in the middle only. At each side the clean surface pulls with a long arrow away from "
            "the soap, and the surface with soap pulls back with a shorter one. The surface runs outward on both sides. Below it, deeper "
            "water flows back to the middle and rises there.")
def runs(c):
    page(c, FULL, 2.45)
    y, m = 4.0, 6.73
    pool(c, 0.2, 0.3, 13.26, y)
    x = m - 1.7
    while x < m + 1.75:
        soap(c, (x, y - 0.03), 90, 0, 0.5, 0.1, corners=6)
        x += 0.24
    words(c, m, y + 0.95, "surface with soap: pulls less", colour="ink")
    for s, pos in ((-1, "right"), (1, "left")):
        e = m + s * 2.0
        c.arrow((e, y + 0.3), (e + s * 1.75, y + 0.3), color=ATTRACT, width=2.4)
        c.arrow((e, y - 0.32), (e + s * 3.4, y - 0.32), color=SEAT, width=2.0)
        c.arrow((e, y - 0.68), (e + s * 1.9, y - 0.68), color=SEAT, width=1.2)
        end = 0.5 if s < 0 else 12.96
        words(c, end, y + 0.72, "clean: pulls harder", pos=pos, colour=ATTRACT)
        pts = [(e + s * 3.6, y - 0.5), (e + s * 4.15, y - 1.2), (e + s * 3.7, y - 2.35), (e + s * 1.7, y - 2.75), (e - s * 0.8, y - 2.5), (e - s * 1.55, y - 1.7)]
        c.path(smooth(pts), color=EDGE, width=1.2, dash="dashed")
        c.arrow((e - s * 1.55, y - 1.7), (e - s * 1.62, y - 1.05), color=EDGE, width=1.2)
        c.arrow((e + s * 1.9, y - 2.74), (e + s * 1.6, y - 2.75), color=EDGE, width=1.2)
    words(c, m + 3.4, y - 1.15, "the surface runs", colour=SEAT)
    words(c, m - 3.4, y - 1.15, "the surface runs", colour=SEAT)
    words(c, m, 0.65, "deeper water flows back", colour=GREY)
