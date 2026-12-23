"""S14, Chapter 1, fig:tie-three-views. One bond in three views, after a lamp of Langmuir."""

from _s14_01 import MARK, PULL, atom, molecule, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

GLASS, HOT = "#4C78A8", "#EA580C"


@figure("s14-01-three-views-one-bond", size=(FULL, 1.95), panels=3, kind="three-views",
        alt="Three panels. What you see: a glass bulb with a glowing wire. What the particles do: two single hydrogen atoms sit on the "
            "glass wall, meet, and leave as one molecule, and the wall gets warm. What the symbols say: H plus H gives H2, and 4.5 eV come out.")
def three(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.6)
    c = see
    c.circle((5, 5.6), 3.2, color=GLASS, width=1.4, fill=tint(GLASS, 0.92))
    c.path([(3.9, 2.6), (3.9, 0.9), (6.1, 0.9), (6.1, 2.6)], color="muted", width=1.0, closed=True, fill="#D1D5DB")
    for y in (1.4, 1.9):
        c.segment((3.9, y), (6.1, y), color="muted", width=0.7)
    c.path([(4.5, 2.6), (3.7, 5.4)], color="ink", width=0.9)
    c.path([(5.5, 2.6), (6.3, 5.4)], color="ink", width=0.9)
    zig = [(3.7, 5.4), (4.0, 6.1), (4.4, 5.4), (4.8, 6.1), (5.2, 5.4), (5.6, 6.1), (6.0, 5.4), (6.3, 5.4)]
    c.path(zig, color=tint(HOT, 0.6), width=5.0)
    c.path(zig, color=HOT, width=1.8)
    c.text((5, 7.4), "hot wire", pos="center", size="footnotesize")
    c = do
    c.path([(0, 0), (10, 0), (10, 1.7), (0, 1.7)], closed=True, color=None, fill=tint(GLASS, 0.75))
    c.text((5, 0.85), "glass of the bulb", pos="center", size="footnotesize")
    for x, s in ((1.2, 1), (4.1, -1)):
        atom(c, (x, 2.6), 0.85)
        c.arrow((x + s * 0.2, 2.6), (x + s * 1.15, 2.6), color=PULL, width=1.4)
    molecule(c, (7.5, 5.9), 0.85, 0.5, turn=0.4)
    c.arrow((7.0, 2.6), (7.3, 4.6), color="ink", width=1.0)
    c.text((2.65, 4.4), "two atoms", pos="center", size="footnotesize")
    c.text((7.5, 7.9), "one molecule", pos="center", size="footnotesize")
    for x in (6.0, 6.9, 7.8):
        c.path([(x, 1.45), (x + 0.15, 1.75), (x - 0.15, 2.05), (x, 2.35)], color=HOT, width=1.1)
    c = symbols
    c.label((5, 6.9), r"\mathrm{H + H \rightarrow H_2}", pos="center", size="large")
    c.text((5, 4.6), "energy that comes out:", pos="center")
    c.label((5, 3.3), r"4.5\ \mathrm{eV}", pos="center", size="large", color=MARK)
