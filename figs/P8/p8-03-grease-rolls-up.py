from _p8_03 import EDGE, GLASS, GREY, HEAD, MARK, OIL, OILEDGE, STRUT, WATER, body, box, cap, cos, floor, foot, math, page, sin

from chb.figlib import FULL, figure

COLOURS = "real"


def soap(c, x, y, a, r=0.062, tail=0.17):
    """One molecule: the head at (x, y), its tail in the direction a."""
    c.segment((x, y), (x + tail * cos(a), y + tail * sin(a)), color=OILEDGE, width=1.1, layer=MARK)
    c.circle((x, y), r, color=HEAD, width=0.4, fill=HEAD, layer=MARK)


@figure("p8-03-grease-rolls-up", size=(FULL, 1.95), kind="drawing",
        alt="Four pictures of oil on a plate under water. First a flat spot in pure water. Then molecules with a head and a tail sit on the "
            "oil and on the plate, and the spot is higher. Then it is nearly a ball. At last a ball of oil floats above the plate.")
def grease(c):
    page(c, FULL, 1.95)
    y, w, v = 1.35, 3.15, 1.25
    for i, (th, words) in enumerate(((35, "water only"), (85, "soap sits down"), (140, "rim walks in"), (0, "carried away"))):
        x0 = 0.15 + i * 3.35
        x = x0 + w / 2
        box(c, x0, y, x0 + w, 4.6, WATER, 0.82)
        floor(c, x0, x0 + w, y, GLASS, 0.35)
        c.text((x, 0.5), STRUT + words)
        if th:
            ft = foot(v, th)
            r = ft / (2 * sin(th))
            m = y - r * cos(th)
            body(c, cap(x, y, ft, th), OIL, OILEDGE, 0.45, 1.3)
        else:
            ft, r = 0.0, (3 * v / (4 * math.pi)) ** (1 / 3)
            m, th = y + r + 0.95, 180
            pts = [(x + r * cos(a), m + r * sin(a)) for a in range(0, 360, 4)]
            body(c, pts, OIL, OILEDGE, 0.45, 1.3)
            c.arrow((x + r + 0.35, m - 0.3), (x + r + 0.35, m + 0.75), color=GREY, width=1.3)
        c.text((x, y + 0.22 if i == 0 else m + (0.0 if th > 90 else 0.45 * r)), STRUT + "oil")
        if i == 0:
            c.text((x, 3.9), STRUT + "water", color=EDGE)
            continue
        n = max(6, int(2 * math.radians(th) * r / 0.3))
        for k in range(n):
            t = -th + 2 * th * (k + 0.5) / n
            a = 90 - t
            soap(c, x + (r + 0.09) * cos(a), m + (r + 0.09) * sin(a), a + 180)
        q = x0 + 0.13
        while q < x0 + w - 0.05:
            if ft == 0 or abs(q - x) > ft / 2 + 0.16:
                soap(c, q, y + 0.24, -90)
            q += 0.27
