"""B3, Chapter 1, fig:tfp-blender-books. Where the two labels are after the blender. 75 and 15 percent are from the abstract of Hershey and Chase 1952; the rest is 100 minus them."""

from _b3 import PHOSPHORUS, SULFUR, WATER, page, tint
from _b3_01 import cell, glass, phage, words
from chb.figlib import FULL, figure


@figure("b3-01-blender-books", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Left a glass after the centrifuge: empty coats swim in the water and the cells lie on the floor. Right two bars of a hundred parts. Of the sulfur 75 parts are in the water and 25 with the cells. Of the phosphorus 15 are in the water and 85 with the cells.")
def blender_books(c):
    page(c, FULL, 2.85)
    glass(c, 2.15, 0.9, 3.4, 5.4, 0.86)
    for x, y in ((1.0, 3.7), (2.2, 4.0), (3.2, 3.6), (1.6, 2.4), (2.85, 2.3)):
        phage(c, x, y, 0.62, full=False)
    for x, y in ((1.05, 1.2), (2.1, 1.2), (3.15, 1.2), (1.55, 1.7), (2.65, 1.7)):
        cell(c, x, y, 0.95, 0.42)
        c.path([(x - 0.25 + 0.05 * k, y + 0.08 * (1 if k % 2 else -1)) for k in range(11)], color="#1E3A8A", width=0.9)
    words(c, 2.15, 0.4, "after the centrifuge")
    x0, w = 5.4, 7.9
    for y, name, ink, out in ((4.55, "sulfur, in the coat", SULFUR, 75), (2.0, "phosphorus, in the thread", PHOSPHORUS, 15)):
        words(c, x0, y + 0.85, name, "right")
        m = x0 + w * out / 100
        c.polygon([(x0, y - 0.45), (m, y - 0.45), (m, y + 0.45), (x0, y + 0.45)], fill=tint(WATER, 0.1), color=ink, width=1.4)
        c.polygon([(m, y - 0.45), (x0 + w, y - 0.45), (x0 + w, y + 0.45), (m, y + 0.45)], fill=tint(ink, 0.4), color=ink, width=1.4)
        for a, b, share, place in ((x0, m, out, "in the water"), (m, x0 + w, 100 - out, "with the cells")):
            words(c, (a + b) / 2, y, str(share))
            words(c, (a + b) / 2 if out == 75 or share == 85 else x0, y - 0.78, place, "center" if out == 75 or share == 85 else "right")
