"""M3, Chapter 12, section 5. The way of a crack in a tile and in a wall of plates."""

# names
from _crack import crack, path_of_crack
from _m3 import CERAMIC, CRACK, arrow, page, rect, says, soft, words
from _m3_12 import PROTEIN

from chb.figlib import BACK, FILL, FULL, figure, tint
# end

H = 3.2


@figure("m3-12-crack-that-turns", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two pieces that are pulled up and down, with a crack from the left edge. In the tile the crack runs straight through to the other side. In the wall of long flat plates with green layers between them the crack goes through no plate: it runs along the layers up and down in many steps, and has got only half as far.")
def turns(c):
    page(c, FULL, H)
    y0, y1 = 1.75, 6.05
    m = (y0 + y1) / 2
    for x0, name in ((0.9, "tile"), (7.4, "wall of plates")):
        x1 = x0 + 5.0
        words(c, (x0 + x1) / 2, 7.2, rf"\textbf{{{name}}}")
        for u in (x0 + 1.0, x1 - 1.0):
            arrow(c, u, y1, u, y1 + 0.7, width=3.0)
            arrow(c, u, y0, u, y0 - 0.7, width=3.0)
    rect(c, 0.9, y0, 5.9, y1, colour=CERAMIC, width=1.2, fill=tint(CERAMIC, 0.72), layer=BACK)
    path_of_crack(c, [(0.9, m), (2.0, m + 0.06), (3.3, m - 0.05), (4.7, m + 0.04), (5.9, m)])
    # plates stand upright, the pull runs along them; the crack climbs along the soft faces
    x0, x1 = 7.4, 12.4
    rect(c, x0, y0, x1, y1, colour=PROTEIN, width=1.2, fill=tint(PROTEIN, 0.45), layer=BACK)
    n, gap, long = 10, 0.07, 1.36
    w = (x1 - x0) / n
    for i in range(n):
        v = y0 - (0.68 if i % 2 else 0.0) - 0.02
        while v < y1:
            a, b = max(v + gap / 2, y0), min(v + long - gap / 2, y1)
            if b - a > 0.05:
                rect(c, x0 + w * i + gap / 2, a, x0 + w * (i + 1) - gap / 2, b, colour=CERAMIC, width=0.7, fill=tint(CERAMIC, 0.68), layer=FILL)
            v += long
    ends = lambda i, k: y0 - (0.68 if i % 2 else 0.0) - 0.02 + long * k
    pts, k0 = [(x0, ends(0, 2))], (2, 2, 1, 2, 2)
    for i, k in enumerate(k0):
        v = ends(i, k)
        pts += [(x0 + w * i, v), (x0 + w * (i + 1), v)]
    pts.append((x0 + w * len(k0), pts[-1][1] - 0.45))
    c.path(pts, color=CRACK, width=2.4)
    words(c, 3.4, 0.55, "straight through", colour="mutedtext")
    words(c, 8.3, 0.55, "along the faces, and stuck", colour="mutedtext")
    says(c, 13.35, 0.2, "drawn")
