"""P7, Chapter 12, fig:pou-lab-clips-on-the-map. Four bars for four invented readings."""

from _p7 import page
from _p7_12 import countries, draw, paper, say, water

from chb.figlib import FULL, MARK, figure

CLIPS = (("A", 7.5, -0.42, -0.35), ("B", 7.5, -0.47, 0.35), ("C", 11.7, -0.05, 0), ("D", 7.5, -0.77, 0))
DOUBT = 0.2


@figure("p7-12-lab-clips-on-the-map", size=(FULL, 3.4), kind="graph",
        alt="The map of iron with four upright bars, each 0.4 volts long. A and B at pH 7.5 around -0.42 and -0.47 volts reach from the metal through the field of dissolved iron. D at pH 7.5 "
            "around -0.77 lies nearly wholly in the field of the safe metal. C at pH 11.7 around -0.05 lies in the field of Fe2O3.")
def clips(c):
    page(c, FULL, 3.4)
    f = paper(c, (1.5, 1.2, 12.9, 7.4), y=(-1.1, 1.0), yt=(-1, -0.5, 0, 0.5, 1))
    countries(c, f)
    draw(c, f, width=0.9)
    water(c, f, upper=0)
    for name, x, u, move in CLIPS:
        x += move
        c.path([f(x - 0.13, u - DOUBT), f(x + 0.13, u - DOUBT), f(x + 0.13, u + DOUBT), f(x - 0.13, u + DOUBT)], closed=True, width=1.2, color="accent", fill="white", layer=MARK)
        c.segment(f(x - 0.13, u), f(x + 0.13, u), width=1.2, color="accent", layer=MARK)
        side = "left" if name == "A" else "right"
        c.text(f(x + (-0.13 if name == "A" else 0.13), u + (0.12 if name in "AB" else -0.05)), r"\textbf{" + name + "}", pos=side, gap=3)
    for words, at in ((r"$\mathrm{Fe}$: safe", (3, -0.85)), (r"$\mathrm{Fe^{2+}}$: dissolves", (3, -0.38)), (r"$\mathrm{Fe_2O_3}$: skin", (9.2, 0.35)), (r"$\mathrm{Fe_3O_4}$", (10.6, -0.515))):
        say(c, f(*at), words, pos="center", gap=0)
