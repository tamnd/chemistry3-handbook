"""P7, Chapter 12, fig:pou-pipes-on-the-map. Four boxes of a report of 1971 on the map of iron."""

from _p7 import page
from _p7_12 import SITES, middle, paper, pipes, say

from chb.figlib import FULL, MARK, figure

# (pH from, pH to, volts from, volts to) against SHE [schwerdtfeger1971]
BOXES = {"F8": (7.9, 8.5, -0.35, -0.02), "E8": (6.7, 8.1, -0.50, -0.18), "D8": (4.4, 6.9, -0.16, 0.18), "C8": (5.4, 6.0, -0.52, -0.47)}
PLACE = {"F8": (8.6, -0.02, "above right"), "E8": (8.12, -0.42, "right"), "D8": (4.4, 0.19, "above right"), "C8": (5.3, -0.495, "left")}


@figure("p7-12-pipes-on-the-map", size=(FULL, 3.4), kind="graph",
        alt="The map of iron with four boxes. C8 from Sardis, 4.8 grams lost, lies low in the field of dissolved iron. F8 from Berwick, 125 grams lost, lies in the fields of the solids. E8, "
            "71 grams, lies across the border of magnetite. D8, 55 grams, lies across the border of dissolved iron and Fe2O3.")
def boxes(c):
    page(c, FULL, 3.4)
    f = paper(c, (1.5, 1.2, 12.9, 7.4), y=(-0.8, 0.3), yt=(-0.8, -0.6, -0.4, -0.2, 0, 0.2), x=(3, 11), xt=range(3, 12))
    middle(c, f, width=0.9)
    grams = pipes()
    for name, (x0, x1, y0, y1) in BOXES.items():
        c.path([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], closed=True, width=1.5, color="accent", layer=MARK)
        x, y, pos = PLACE[name]
        words = f"{name}, {SITES[name[0]]}: {grams[name][2]:g} g"
        say(c, f(x, y), words, pos=pos, gap=2)
    for words, at in ((r"$\mathrm{Fe}$: safe", (4, -0.7)), (r"$\mathrm{Fe^{2+}}$: dissolves", (4.4, -0.33)), (r"$\mathrm{Fe_2O_3}$: skin", (9.6, 0.2)), (r"$\mathrm{Fe_3O_4}$: skin", (9.9, -0.56))):
        say(c, f(*at), words, pos="center", gap=0)
