"""T6, Chapter 10, opening. The way to a grain in three views."""

# names
from _t6 import A, B, GREY, LINE, TANK, mol, page, panel, scatter, tint, words
from _t6_10 import FILM, REACT, bar, grain, solid, water

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-10-three-views-film", size=(FULL, H), kind="three-views",
        alt="Three views of the way to a grain. What you see: water streams past a bead. What the molecules do: many violet molecules above, few in the still layer, and at the surface they turn into ringed B. What the symbols say: one over k observed is one over k m plus one over k s.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.35, "What you see")
    for y in (2.35, 2.95, 5.35, 5.95):
        c.arrow((0.5, y), (4.0, y), color=TANK, width=1.4)
    c.circle((2.25, 4.15), 0.85, fill=tint(LINE, 0.55), color=LINE, width=1.4)
    words(c, 2.25, 0.85, ["A stream runs", "past a grain."])
    panel(c, 4.55, 0.1, 8.95, 7.35, "What the molecules do")
    solid(c, 4.85, 1.75, 8.65, 2.35)
    water(c, 4.85, 2.35, 8.65, 4.0, share=0.86, colour=GREY)
    c.segment((4.85, 4.0), (8.65, 4.0), color=GREY, width=0.9, dash="dashed")
    words(c, 8.55, 3.75, "still", pos="left", colour="mutedtext")
    for x, y in scatter(13, 4.9, 4.15, 8.6, 6.5, 0.14, seed=5):
        mol(c, x, y, "A", 0.13)
    for x, y in ((5.3, 3.55), (6.5, 3.35), (7.3, 3.0), (5.9, 2.75)):
        mol(c, x, y, "A", 0.13)
    for x in (5.15, 6.85, 7.9):
        mol(c, x, 2.52, "B", 0.13)
    c.path([(6.5, 3.2), (6.75, 3.0), (6.6, 2.85), (6.8, 2.7)], color=LINE, width=1.1, arrow="->")
    words(c, 6.75, 0.85, ["Through the still layer", "each one walks by chance."])
    panel(c, 9.1, 0.1, 13.35, 7.35, "What the symbols say")
    words(c, 11.2, 5.4, r"$\frac{1}{k_\mathrm{obs}} = \frac{1}{k_\mathrm{m}} + \frac{1}{k_\mathrm{s}}$")
    bar(c, 9.6, 3.3, ((1.9, FILM), (1.3, REACT)), 1.0, h=0.6, names=("film", "surface"))
    words(c, 11.2, 0.85, ["Two resistances", "in a row add."])
