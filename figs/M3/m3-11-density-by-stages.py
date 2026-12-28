"""M3, Chapter 11, Section 11.5. The density of a sintering body in three stages, with the inside of the body in each stage."""

# names
import math

from _m3 import CERAMIC, GREY, LINE, line, page, plot, rect, says, words
from _m3_11 import crowd, settled, warm
from _micro import cells, clip, grains, shrink

from chb.figlib import BACK, FULL, MAIN, MARK, figure, tint
# end

H = 3.45


@figure("m3-11-density-by-stages", size=(FULL, H), kind="graph",
        alt="A graph of the density in percent of the full one against time without numbers. The line climbs slowly from 60 to 65 percent, then steeply to 92, and then slowly to nearly 100. The three parts are shaded and called necks, channels and single pores. Above each part is a picture: round grains with necks, grains with a net of channels between them, and closely fitting grains with a few small pores.")
def draw(c):
    page(c, FULL, H)
    x0, x1 = 1.6, 12.9
    at = plot(c, (x0, 1.25, x1, 4.55), (0, 3), (50, 100), (), (50, 60, 70, 80, 90, 100), "time", "share of the full density, percent", grid=True, drop=0.45)


    def dense(t):                                               # the model: slow, steep, slow
        pts = ((0.0, 60.0, 3.0), (0.8, 65.0, 13.0), (2.0, 92.0, 11.0), (3.0, 99.0, 2.0))
        for (a, u, p), (b, v, q) in zip(pts, pts[1:]):
            if t <= b:
                s, h = (t - a) / (b - a), b - a
                return u * (1 + 2 * s) * (1 - s) ** 2 + h * p * s * (1 - s) ** 2 + v * s * s * (3 - 2 * s) + h * q * s * s * (s - 1)


    line(c, at, [(3 * i / 90, dense(3 * i / 90)) for i in range(91)], colour=CERAMIC, width=2.2)
    stages = ((0.0, 0.8, "necks"), (0.8, 2.0, "channels"), (2.0, 3.0, "single pores"))
    for k, (a, b, name) in enumerate(stages):
        u, v = at(a, 50)[0], at(b, 50)[0]
        rect(c, u, 1.25, v, 4.55, colour=None, width=0, fill=tint(GREY, (0.78, 0.9, 0.78)[k]), layer=BACK)
        words(c, (u + v) / 2, 1.5, name)
        if k:
            c.segment((u, 1.25), (u, 4.55), color="#64748B", width=1.0, dash="dashed")
        w, h = 2.8, 2.6
        left, low = (u + v) / 2 - w / 2, 5.35
        if k == 0:
            rect(c, left, low, left + w, low + h, colour=None, width=0, fill="#FFFFFF")
            balls = settled(w, h, [0.29 + 0.03 * (i % 3) for i in range(16)], seed=5)
            for x, y, r in balls:
                c.circle((left + x, low + y), r, fill="#F3DBBB", color=CERAMIC, width=1.0)
            for i, (x, y, r) in enumerate(balls):
                for p, q, s in balls[:i]:
                    d = math.hypot(p - x, q - y)
                    if d < 1.1 * (r + s):
                        m, n = ((p - x) / d, (q - y) / d), (-(q - y) / d, (p - x) / d)
                        g = 0.13
                        f, e = math.sqrt(r * r - g * g), d - math.sqrt(s * s - g * g)
                        c.polygon([(left + x + m[0] * u1 + n[0] * v1, low + y + m[1] * u1 + n[1] * v1) for u1, v1 in ((f - 0.03, g), (e + 0.03, g), (e + 0.03, -g), (f - 0.03, -g))], fill="#F3DBBB", color="#F3DBBB", width=0.4, layer=MAIN)
                        for z in (-1, 1):
                            c.segment((left + x + m[0] * (f - 0.02) + z * n[0] * g, low + y + m[1] * (f - 0.02) + z * n[1] * g), (left + x + m[0] * (e + 0.02) + z * n[0] * g, low + y + m[1] * (e + 0.02) + z * n[1] * g), color=CERAMIC, width=1.0)
        else:
            more = 0.3 if k == 1 else 0.0                       # the channels go on outside the picture
            seeds, pores = crowd(w + 2 * more, h + 2 * more, (0, 25, 15)[k], seed=(0, 4, 8)[k], holes=0.12 if k == 1 else 0.075)
            polys = cells(seeds, w + 2 * more, h + 2 * more)
            if k == 1:
                for i, p in enumerate(polys):
                    q = [(x - more, y - more) for x, y in shrink(p, 0.035)]
                    for wall in ((1, 0, w), (-1, 0, 0), (0, 1, h), (0, -1, 0)):
                        q = clip(q, *wall)
                    if len(q) > 2:
                        c.polygon([(left + x, low + y) for x, y in q], fill=warm(i), color=CERAMIC, width=1.0)
                for x, y, r in pores:
                    if r < x - more < w - r and r < y - more < h - r:
                        c.circle((left + x - more, low + y - more), r, fill="#FFFFFF", color="#FFFFFF", width=0.4, layer=MARK)
            else:
                grains(c, polys, left, low, 1.0, fill=warm, color=CERAMIC, width=1.0, frame=False)
                for x, y, r in pores[::2]:
                    c.circle((left + x, low + y), r, fill="#FFFFFF", color=LINE, width=0.9, layer=MARK)
        rect(c, left, low, left + w, low + h, width=1.2, layer=MARK)
    says(c, 13.35, 0.3, "model, white: pores")
