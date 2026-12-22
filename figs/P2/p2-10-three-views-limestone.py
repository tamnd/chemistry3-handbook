"""P2, Chapter 10, fig:sto-three-views. Limestone in full water, in three views."""

from _p2_10 import CLEAR, STONE, STONE_LINE, block, box, disc, spread

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

EQ = ch.equation({"CaCO3": 1}, {"Ca^2+": 1, "CO3^2-": 1}, {"CaCO3": "s", "Ca^2+": "aq", "CO3^2-": "aq"})
LEFT, RIGHT = EQ.split("\\longrightarrow")


@figure("p2-10-three-views-limestone", size=(FULL, 2.6), kind="three-views",
        alt="What you see: a grey stone in a glass of clear water. What the particles do: a crystal edge of calcium and "
            "carbonate ions, two pairs of ions in the water, one arrow out of the crystal and one back. What the symbols "
            "say: solid calcium carbonate, two arrows, one calcium ion and one carbonate ion in water.")
def three_views(c):
    for x, words in ((2.9, "what you see"), (12.6, "what the particles do"), (22.6, "what the symbols say")):
        c.text((x, 9.3), words)
    c.path([(0.6, 0.6), (5.2, 0.6), (5.2, 6.4), (0.6, 6.4)], closed=True, color=None, fill=CLEAR)
    c.path([(0.45, 8.2), (0.6, 7.9), (0.6, 0.6), (5.2, 0.6), (5.2, 7.9), (5.35, 8.2)], width=1.0)
    c.path([(1.5, 0.65), (1.3, 1.5), (1.9, 2.3), (3.0, 2.5), (4.0, 2.0), (4.4, 1.2), (4.2, 0.65)], closed=True, color=STONE_LINE,
           width=0.9, fill=STONE)
    c.path([(1.9, 2.3), (2.4, 1.6), (3.3, 1.5), (4.0, 2.0)], color=STONE_LINE, width=0.6)
    box(c, 8.0, 0.6, 17.2, 8.4)
    block(c, 8.8, 1.35, 7, 2, step=1.27)
    spread(c, {"Ca^2+": 2, "CO3^2-": 2}, 8.1, 5.0, 17.1, 8.3, seed=3)
    c.arrow((11.4, 3.4), (11.4, 4.9), width=1.6)
    c.arrow((13.9, 4.9), (13.9, 3.4), width=1.6)
    c.label((22.6, 7.2), LEFT, pos="center")
    c.arrow((22.2, 6.4), (22.2, 4.6), width=1.2)
    c.arrow((23.0, 4.6), (23.0, 6.4), width=1.2)
    c.label((22.6, 3.7), RIGHT, pos="center")
    disc(c, (8.5, -0.4), "Ca^2+")
    c.text((9.15, -0.4), "calcium ion", pos="right", gap=0)
    disc(c, (14.0, -0.4), "CO3^2-")
    c.text((14.85, -0.4), "carbonate ion", pos="right", gap=0)
    c.text((22.6, -0.4), "not to scale", color="muted")
