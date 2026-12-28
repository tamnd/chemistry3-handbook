"""M3, Chapter 11, Summary. Four routes, what moves in each, and the sign that stays behind."""

# names
from _m3 import CERAMIC, LINE, page, rect, says, words
from _m3_11 import casting, crowd, oval, warm, wholes
from _micro import cells, grains

from chb.figlib import FILL, FULL, MARK, figure
# end

H = 3.4


@figure("m3-11-summary-routes", size=(FULL, H), kind="drawing",
        alt="Four rows. From a melt: heat goes out through the wall, and long grains stay. From a liquid that sets: water goes out, and small pores or cracks stay. From a gas: atoms come to a surface, and a thin film of even or uneven thickness stays. From a powder: atoms go to the necks, and grains with a few pores stay. Each row has a small picture.")
def draw(c):
    page(c, FULL, H)
    for x, head in ((3.0, "the route"), (7.4, "what moves"), (11.4, "the sign that stays")):
        words(c, x - (0.0 if x > 3 else 0.35), 8.25, r"\textbf{" + head + "}")
    rows = (("a melt that sets", ["heat, out through", "the wall"], "long grains"), ("a liquid that sets", ["water, out of", "the net"], ["small pores,", "cracks"]), ("a gas", ["atoms, to a place", "on the ground"], "a thin film"), ("a powder", ["atoms, along borders", "to the necks"], ["grains", "and pores"]))
    for k, (route, moves, sign) in enumerate(rows):
        y = 6.15 - 1.8 * k
        c.segment((0.3, y + 1.72), (13.2, y + 1.72), color="#94A3B8", width=0.8)
        words(c, 0.4, y + 0.82, route, pos="right")
        words(c, 5.9, y + 0.82, moves, pos="right")
        x0, w, h = 9.35, 1.95, 1.4
        if k == 0:
            seeds, grain, zone = casting(w, h, True, False, 0.0, 0.2, 2)
            wholes(c, seeds, grain, w, h, x0, y + 0.12, 1.0, width=0.8)
        elif k == 1:
            rect(c, x0, y + 0.12, x0 + w, y + 0.12 + h, colour=None, width=0, fill="#EAC899", layer=FILL)
            for i in range(7):
                for j in range(5):
                    oval(c, x0 + 0.14 + 0.28 * i, y + 0.26 + 0.28 * j, 0.045, 0.045, width=0.5, color="#8A5A2B")
            c.path([(x0 + 0.9, y + 0.12 + h), (x0 + 0.84, y + 1.1), (x0 + 0.98, y + 0.75), (x0 + 0.92, y + 0.4)], color="#FFFFFF", width=3.4, layer=MARK)
        elif k == 2:
            rect(c, x0, y + 0.12, x0 + w, y + 0.95, colour=None, width=0, fill="#C9D0DA", layer=FILL)
            rect(c, x0, y + 0.95, x0 + w, y + 1.12, colour="#8A5A2B", width=0.8, fill="#EAC899", layer=FILL)
        else:
            seeds, pores = crowd(w, h, 22, seed=5, holes=0.09)
            grains(c, cells(seeds, w, h), x0, y + 0.12, 1.0, fill=warm, color=CERAMIC, width=0.8, frame=False)
            for u, v, q in pores[::2]:
                oval(c, x0 + u, y + 0.12 + v, q, q, width=0.8, color=LINE)
        rect(c, x0, y + 0.12, x0 + w, y + 0.12 + h, width=1.1, layer=MARK)
        words(c, x0 + w + 0.2, y + 0.82, sign, pos="right")
    says(c, 13.35, 0.3, "drawn")
