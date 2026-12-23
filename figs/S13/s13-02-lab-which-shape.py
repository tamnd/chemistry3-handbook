"""S13, Chapter 2, fig:foi-lab-shapes. Three boards with their ways and no shape drawn: which shape hides under which?"""

from _s13_02 import BACKWAY, WAY
from _s13_02_lab import BOARD, STARTS, box_way, draw, round_way, touched, wedge_way

from chb.figlib import BACK, FULL, figure

SETS = ([round_way(x, 25.5, 19.0, 34.0) for x in STARTS], [box_way(x, 25.5, 19.0, 27.0) for x in STARTS], [wedge_way(x, 25.5, 19.0, 24.0) for x in STARTS])
assert [touched(w) for w in SETS] == [7, 7, 7]


@figure("s13-02-lab-which-shape", size=(FULL, 2.0), panels=3, kind="drawing",
        alt="Three boards from above. In each, 13 lines go straight through and 7 lines side by side stop. On the first board they leave "
            "in many directions, on the second they come straight back, on the third they leave to the left and to the right.")
def shapes(*panels):
    for c, ways in zip(panels, SETS):
        c.view(-1, 61, -3, 62)
        c.polygon([(0, 0), (BOARD, 0), (BOARD, BOARD), (0, BOARD)], fill="#FBF7F0", color="#7C5A3A", width=0.8, layer=BACK)
        draw(c, ways, WAY, BACKWAY)
        c.caption = ""
