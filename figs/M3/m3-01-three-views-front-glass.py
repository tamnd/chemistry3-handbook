"""M3, Chapter 1, The opening. The front glass in three views."""

# names
import math

from _m3 import CERAMIC, LINE, METAL, arrow, page, rect, says, words
from _m3_01 import SCREEN, draw_net, loose, net, relaxed
from _micro import cells

from chb.figlib import FILL, FULL, MAIN, figure, tint
# end

H = 2.5


@figure("m3-01-three-views-front-glass", size=(FULL, H), kind="three-views", aspect="auto",
        alt="Three pictures side by side. A thin clear pane, a round field with a net of silicon and oxygen without order, and the formula SiO2 with the number 5.5 on the scale of Mohs above the 4 to 4.5 of a steel key.")
def draw(c):
    page(c, FULL, H)
    s = 13.46 / 3
    for k, head in enumerate(("What you see", "What the particles do", "What you write")):
        words(c, s * (k + 0.5), 5.95, head)
    for k in (1, 2):
        c.segment((s * k, 0.7), (s * k, 5.7), color="light", width=0.8)
    for dx, dy, share in ((0.0, 0.0, 0.0), (0.12, -0.12, 0.0)):
        c.path([(0.6 + dx, 2.6 + dy), (3.1 + dx, 2.2 + dy), (3.9 + dx, 4.9 + dy), (1.4 + dx, 5.3 + dy)], closed=True, color=LINE, width=1.0,
               fill=SCREEN if dx == 0 else "#B9CFE4", layer=MAIN if dx == 0 else FILL)
    for x in (1.7, 2.1):
        c.segment((x, 3.0), (x + 0.45, 4.5), color="#ffffff", width=2.4)
    words(c, 0.5 * s, 1.35, ["a clear pane,", "about 0.6 mm thin"])
    box, m = 3.4, (1.5 * s, 3.75)
    spots, pairs = relaxed(*net(cells(loose(0.42, box, box, seed=12), box + 0.42, box + 0.42), box, box), 0.42, box, box)
    good = [math.dist(q, (box / 2, box / 2)) < 1.53 for q in spots]
    pairs = [(i, j) for i, j in pairs if good[i] and good[j]]
    names = sorted({i for t in pairs for i in t})
    spots, pairs = [spots[i] for i in names], [(names.index(i), names.index(j)) for i, j in pairs]
    draw_net(c, m[0] - box / 2, m[1] - box / 2, spots, pairs, oxygen=0.075, silicon=0.09)
    c.circle(m, 1.68, color="ink", width=1.4)
    words(c, 1.5 * s, 1.35, ["a net without order, drawn flat:", "dots silicon, rings oxygen"])
    words(c, 2.5 * s, 4.75, r"\Large $\mathrm{SiO_2}$")
    words(c, 2.5 * s, 4.1, "with other metal ions", colour="mutedtext")
    x0, x1, y = 2.5 * s - 1.65, 2.5 * s + 1.65, 2.75
    c.path([(x0, y), (x1, y)], arrow="->", width=1.0)
    for v in (3, 4, 5, 6, 7):
        x = x0 + (v - 2.7) / 4.8 * (x1 - x0)
        c.segment((x, y - 0.07), (x, y + 0.07), width=0.8)
        words(c, x, y - 0.32, str(v))
    for a, b, w in ((4, 4.5, "a key"), (5.42, 5.58, "glass")):
        u, v = (x0 + (t - 2.7) / 4.8 * (x1 - x0) for t in (a, b))
        rect(c, u, y + 0.1, v, y + 0.34, colour=METAL if a == 4 else CERAMIC, width=0.8, fill=tint(METAL if a == 4 else CERAMIC, 0.5))
        words(c, (u + v) / 2, y + 0.62, w)
    words(c, 2.5 * s, 1.35, ["a formula, and 5.5", "on the scale of Mohs"])
    says(c, 13.35, 0.3, "drawn")
