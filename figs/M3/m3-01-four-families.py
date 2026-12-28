"""M3, Chapter 1, Section 5. Four families and what holds them."""

# names
import math
import random

from _m3 import CERAMIC, COMPOSITE, METAL, POLYMER, line, page, rect, says, words

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 2.7


@figure("m3-01-four-families", size=(FULL, H), kind="map",
        alt="Four cards. Metals in grey, plus signs in a pool of electrons. Ceramics and glasses in brown, a net of two kinds of balls. Polymers in green, long chains. Composites with stripes, round threads in a second solid. Under each card stand examples.")
def draw(c):
    page(c, FULL, H)
    s, W, h, y0 = 13.4 / 4, 3.05, 2.6, 3.1
    data = (("metals", METAL, ["free electrons,", "shared by all"], ["copper, steel,", "aluminium"]), ("ceramics, glasses", CERAMIC, ["a net of bonds,", "nothing free"], ["brick, porcelain,", "window"]),
            ("polymers", POLYMER, ["strong along the", "chain only"], ["polyethylene,", "nylon, rubber"]), ("composites", COMPOSITE, ["two of them, with", "a border between"], ["bone, tyre, wood,", "circuit board"]))
    r = random.Random(2)
    for k, (name, colour, hold, who) in enumerate(data):
        x0 = 0.1 + s * k + (s - W) / 2
        words(c, x0 + W / 2, y0 + h + 0.35, rf"\textbf{{{name}}}", colour=colour)
        rect(c, x0, y0, x0 + W, y0 + h, colour=colour, width=1.4, fill=tint(colour, 0.9), layer=BACK)
        words(c, x0 + W / 2, 2.55, hold, line=0.38)
        words(c, x0 + W / 2, 1.35, who, colour="mutedtext", line=0.38)
        if k == 0:
            spots = [(x0 + 0.5 + 0.68 * i, y0 + 0.45 + 0.85 * j) for i in range(4) for j in range(3)]
            for x, y in spots:
                c.circle((x, y), 0.25, fill=tint(METAL, 0.45), color=METAL, width=0.9)
                words(c, x, y, "$+$")
            n = 0
            while n < 26:
                x, y = x0 + r.uniform(0.1, W - 0.1), y0 + r.uniform(0.1, h - 0.1)
                if all(math.dist((x, y), p) > 0.33 for p in spots):
                    c.circle((x, y), 0.045, n=16, fill="#1D4ED8", color="#1D4ED8", width=0.3)
                    n += 1
        elif k == 1:
            for i in range(5):
                for j in range(4):
                    x, y = x0 + 0.4 + 0.56 * i, y0 + 0.45 + 0.57 * j
                    if i < 4:
                        c.segment((x, y), (x + 0.56, y), color=CERAMIC, width=1.8, layer=FILL)
                    if j < 3:
                        c.segment((x, y), (x, y + 0.57), color=CERAMIC, width=1.8, layer=FILL)
                    c.circle((x, y), 0.13 if (i + j) % 2 else 0.19, fill=CERAMIC if (i + j) % 2 else "#ffffff", color=CERAMIC, width=1.0)
        elif k == 2:
            for j in range(6):
                f, y = r.uniform(0, 6), y0 + 0.28 + 0.41 * j
                pts = [(x0 + 0.12 + (W - 0.24) * i / 40, y + 0.13 * math.sin(f + 0.33 * i) + 0.05 * math.sin(2 * f + 0.8 * i)) for i in range(41)]
                c.path(pts, color=POLYMER, width=1.7)
                for p in pts[2::5]:
                    c.circle(p, 0.055, n=16, fill=POLYMER, color=POLYMER, width=0.3)
        else:
            for i in range(14):
                c.path([(x0 + max(0, -1.2 + 0.3 * i), y0 + max(0, 1.2 - 0.3 * i)), (x0 + min(W, 1.4 + 0.3 * i), y0 + min(h, 1.4 + 1.2 - 0.3 * i))], color=None, width=0)
            for i in range(5):
                for j in range(4):
                    x, y = x0 + 0.38 + 0.56 * i + (0.14 if j % 2 else -0.06), y0 + 0.38 + 0.61 * j
                    c.circle((x, y), 0.21, fill="#ffffff", color=COMPOSITE, width=1.1)
                    for t in (-0.1, 0, 0.1):
                        a = math.sqrt(0.21 ** 2 - t * t) * 0.95
                        q = [(x + (u * a - t) * 0.7071, y + (u * a + t) * 0.7071) for u in (-1, 1)]
                        c.segment(*q, color=COMPOSITE, width=0.7)
    says(c, 13.35, 0.3, "drawn, the small pictures not to one scale")
