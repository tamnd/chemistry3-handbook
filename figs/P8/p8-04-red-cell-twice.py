from _p8 import both
from _p8_04 import EDGE, FULL, GREY, HEAD, MAIN, MARK, OIL, OILEDGE, figure, math, page, quad, soap, tint, words

COLOURS = "real"


@figure("p8-04-red-cell-twice", size=(FULL, 2.6), kind="particles",
        alt="Left, a red blood cell cut through its middle, a disc that is thinner in the centre. Middle, two answers for its skin: one row "
            "of molecules with two tails each, or two rows with the tails inside. Right, what the fats of one millilitre of blood then "
            "cover on a trough: 0.68 square metres for one row, or 1.36, twice as much, for two rows.")
def cell(c):
    page(c, FULL, 2.6)
    pts = []
    for i in range(121):
        t = math.pi * i / 120
        r = 1.55 * math.sin(t)
        z = 0.72 * math.cos(t) * (0.42 + 1.25 * (r / 1.55) ** 2)
        pts.append((r, z))
    x, y = 1.8, 3.3
    c.path(both(pts, x, y), closed=True, color=HEAD, width=2.2, fill=tint(HEAD, 0.7), layer=MAIN)
    words(c, x, 5.0, "a red cell,")
    words(c, x, 4.6, "cut open")
    words(c, x, 1.9, "136 µm²")
    words(c, x, 1.5, "of skin")
    for y, rows, size, name in ((4.85, 1, 0.68, "one row"), (1.75, 2, 1.36, "two rows")):
        c.arrow((3.55, 3.3), (4.35, y - 0.1 if rows == 1 else y + 0.3), color=GREY, width=1.2)
        base = y + (0.45 if rows == 2 else 0.2)
        for k in range(7):
            q = 4.85 + 0.42 * k
            for s in (1, -1)[:rows]:
                p = (q, base) if s > 0 else (q, base - 1.42)
                for e in (-0.09, 0.09):
                    soap(c, (p[0] + e, p[1] - 0.05 * s), 270 if s > 0 else 90, 0, 0.6, 0.02, corners=6)
                c.circle(p, 0.15, fill=HEAD, color="white", width=0.5, layer=MARK)
        words(c, 6.1, base + 0.42, name + " in the skin")
        c.arrow((7.9, y - 0.15), (8.6, y - 0.15), color=GREY, width=1.2)
        a = 1.45
        w = a * size / 0.68
        quad(c, 9.0, y - 0.6, 9.0 + w, y + 0.4, OIL, 0.6, MAIN, OILEDGE)
        words(c, 9.0 + w / 2, y - 0.1, f"{size:.2f} m²")
        words(c, 9.0, y + 0.72, "on the trough", pos="right", colour=EDGE, gap=0)
