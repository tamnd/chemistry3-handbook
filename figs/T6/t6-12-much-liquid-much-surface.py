"""T6, Chapter 12, Section 12.4. Two models of one cubic metre."""

from _t6 import GREY, LINE, TANK, page, rect, says, tint, words
from _t6_12 import REACT, bubble, crowd, liquid

from chb.figlib import FILL, FULL, figure

H = 2.95


@figure("t6-12-much-liquid-much-surface", size=(FULL, H), kind="drawing",
        alt="Two cubes of one cubic metre with two bars beside each. The bubble column is full of liquid with bubbles in it: 0.90 cubic metres of liquid and 200 square metres of surface. The column with a film is mostly gas between wet sheets: 0.050 cubic metres of liquid and 500 square metres of surface.")
def way(c):
    page(c, FULL, H)
    for i, (name, vol, area) in enumerate((("bubble column", 0.90, 200), ("column with a film", 0.05, 500))):
        x0 = 0.4 + 6.8 * i
        x1, y0, y1 = x0 + 2.9, 1.5, 4.4
        words(c, x0 + 2.9, 7.0, name)
        if i == 0:
            liquid(c, x0, y0, x1, y1, share=0.7)
            for x, y, r in crowd([0.15] * 24 + [0.1] * 26, x0, y0, x1, y1, seed=4):
                bubble(c, x, y, r, width=0.8, shine=False)
        else:
            for j in range(7):
                xs = x0 + 0.2 + 2.5 * j / 6
                rect(c, xs, y0 + 0.03, xs + 0.11, y1 - 0.03, colour=None, width=0, fill=tint(TANK, 0.35), layer=FILL)
                c.segment((xs, y0 + 0.03), (xs, y1 - 0.03), color=LINE, width=1.2)
            c.arrow((x0 + 0.42, y0 + 0.3), (x0 + 0.42, y1 - 0.4), color=GREY, width=1.2)
            c.arrow((x0 + 1.68, y0 + 0.3), (x0 + 1.68, y1 - 0.4), color=GREY, width=1.2)
        rect(c, x0, y0, x1, y1, colour=LINE, width=1.4)
        words(c, (x0 + x1) / 2, 1.1, "1 m³ of vessel")
        # two bars
        for x, share, col, top in ((x1 + 0.6, vol, TANK, "0.90 m³" if i == 0 else "0.050 m³"), (x1 + 1.9, area / 500, REACT, f"{area} m²")):
            rect(c, x, y0, x + 0.75, y0 + 4.0 * share, colour=col, width=1.2, fill=tint(col, 0.6))
            words(c, x + 0.37, y0 + 4.0 * share + 0.27, top)
        words(c, x1 + 0.97, 1.1, "liquid", colour=TANK)
        words(c, x1 + 2.27, 1.1, "surface", colour=REACT)
        c.segment((x1 + 0.45, y0), (x1 + 2.8, y0), color=LINE, width=1.0)
    says(c, 13.35, 0.25, "invented numbers, drawn not to scale")
