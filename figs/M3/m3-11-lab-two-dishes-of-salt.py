"""M3, Chapter 11, Lab. The two dishes of the lab in the evening, and what is expected on dark paper the next day."""

# names
import math
import random

from _m3 import LINE, page, rect, says, words

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 3.55


@figure("m3-11-lab-two-dishes-of-salt", size=(FULL, H), kind="drawing",
        alt="Upper half: two flat dishes with salt, with the labels LAB, do not eat, dry and LAB, do not eat, damp, and five drops above the second one. Lower half, on two sheets of dark paper: on the left a flat heap of loose cubes with a round enlarged view in which the cubes only touch, on the right a cake in one large and two small pieces with an enlarged view in which small crumbs of salt join the cubes.")
def draw(c):
    page(c, FULL, H)
    SALT, EDGE = "#FFFFFF", "#64748B"
    r = random.Random(3)
    words(c, 0.35, 8.65, r"\textbf{in the evening}", pos="right")
    for k, (mid, name) in enumerate(((3.6, "dry"), (10.0, "damp"))):
        y = 6.0
        c.path([(mid - 2.0, y + 0.95), (mid - 1.75, y), (mid + 1.75, y), (mid + 2.0, y + 0.95)], color=LINE, width=1.8)
        c.path([(mid - 1.79, y + 0.05), (mid + 1.79, y + 0.05), (mid + 1.87, y + 0.42), (mid - 1.87, y + 0.42)], closed=True, color=EDGE, width=0.8, fill="#FFFFFF", layer=FILL)
        for _ in range(240):
            u, v = r.uniform(-1.76, 1.76), r.uniform(0.09, 0.37)
            c.circle((mid + u, y + v), 0.02, fill="#94A3B8", color="#94A3B8", width=0.2)
        rect(c, mid - 1.45, y - 1.02, mid + 1.45, y - 0.12, width=1.0, fill="#FFFDF3")
        words(c, mid, y - 0.37, "LAB, do not eat", size="footnotesize")
        words(c, mid, y - 0.77, r"\textbf{" + name + "}", size="footnotesize")
        if k:
            for i in range(5):
                u, v = mid - 1.3 + 0.65 * i, y + 1.35 + 0.18 * (i % 2)
                c.path([(u, v + 0.24), (u - 0.09, v + 0.02), (u - 0.06, v - 0.07), (u, v - 0.1), (u + 0.06, v - 0.07), (u + 0.09, v + 0.02)], closed=True, color="#1D4ED8", width=0.8, fill="#BFDBFE")
            words(c, mid + 1.75, y + 1.42, "five drops", pos="right", size="footnotesize")
    words(c, 0.35, 4.45, r"\textbf{the next day, on dark paper}", pos="right")


    def cube(x, y, s, a):
        return [(x + s * math.cos(a + math.pi * (0.25 + 0.5 * q)), y + s * math.sin(a + math.pi * (0.25 + 0.5 * q))) for q in range(4)]


    for k, x0 in enumerate((0.35, 6.95)):
        y0, w, h = 1.15, 6.05, 2.95
        rect(c, x0, y0, x0 + w, y0 + h, width=1.0, fill="#2B3440", layer=FILL)
        if k == 0:
            for _ in range(430):
                u, v = r.gauss(0, 0.5), r.gauss(0, 0.42)
                if math.hypot(u / 1.2, v / 1.05) < 1:
                    c.polygon(cube(x0 + 1.55 + u, y0 + 1.45 + v, 0.055, r.uniform(0, 1.5)), fill=SALT, color=EDGE, width=0.3)
        else:
            for pts in ([(0.35, 1.0), (0.6, 0.6), (1.5, 0.45), (2.4, 0.65), (2.6, 1.3), (2.45, 1.75), (1.9, 1.9), (1.7, 1.65), (1.1, 1.75), (0.5, 1.5)], [(1.75, 2.15), (2.35, 2.05), (2.55, 2.45), (2.1, 2.7), (1.7, 2.5)], [(0.5, 1.95), (1.05, 2.05), (1.0, 2.5), (0.55, 2.45)]):
                c.path([(x0 + u, y0 + v) for u, v in pts], closed=True, color=EDGE, width=1.0, fill=SALT)
            for _ in range(45):
                c.polygon(cube(x0 + r.uniform(0.3, 2.7), y0 + r.uniform(0.2, 2.8), 0.05, r.uniform(0, 1.5)), fill=SALT, color=EDGE, width=0.3)
        mx, my, big = x0 + 4.5, y0 + h / 2, 1.33
        c.circle((mx, my), big, fill="#55606E", color="#E2E8F0", width=1.6)
        s = 0.36
        some = ((-0.66, -0.42, 0.0), (0.03, -0.44, 0.0), (0.72, -0.38, 0.12), (-0.33, 0.27, 0.0), (0.4, 0.29, -0.06), (0.02, 0.93, 0.05))
        for u, v, a in some:
            c.polygon(cube(mx + u, my + v, s * math.sqrt(2) * 0.93, a), fill=SALT, color=EDGE, width=1.0)
        if k:
            for u, v in ((-0.315, -0.72), (-0.315, -0.12), (0.375, -0.68), (0.375, -0.1), (0.03, 0.0), (0.03, 0.56), (-0.6, -0.08), (0.7, -0.05), (-0.25, 0.61), (0.3, 0.63)):
                c.circle((mx + u, my + v), 0.075, fill="#BFDBFE", color="#1D4ED8", width=0.7, layer=MARK)
        words(c, x0 + 1.6, 0.85, ("loose grains", "a cake in pieces")[k], size="footnotesize")
        words(c, mx, 0.85, ("they only touch", "new salt joins them")[k], size="footnotesize")
    says(c, 13.35, 0.3, "drawn, what we expect and not what somebody saw")
