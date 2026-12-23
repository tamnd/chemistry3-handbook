"""S13, Chapter 2, fig:foi-lab-paths. A computed model of the home lab: 20 rolls under a board of 60 cm, a box 13 cm wide."""

from _s13_02 import BACKWAY, WAY
from _s13_02_lab import BALL, BOARD, STARTS, box_way, draw, touched

from chb.figlib import BACK, HALF, figure

MIDDLE, WIDTH, FRONT = 37.5, 13.0, 24.0
WAYS = [box_way(x, MIDDLE, WIDTH, FRONT) for x in STARTS]
assert touched(WAYS) == 5 and 5 / 20 * BOARD - BALL == WIDTH


@figure("s13-02-lab-hidden-paths", size=(HALF, 2.6), kind="graph",
        alt="A square board from above, 60 cm wide, with 20 marks at equal distances along its front edge. From 15 marks a line goes "
            "straight through. From 5 marks side by side the line stops and comes back. A dashed box stands where they stop.")
def paths(c):
    c.view(-3, 63, -9, 63)
    c.polygon([(0, 0), (BOARD, 0), (BOARD, BOARD), (0, BOARD)], fill="#FBF7F0", color="#7C5A3A", width=0.8, layer=BACK)
    draw(c, WAYS, WAY, BACKWAY)
    c.points([(x, 0) for x in STARTS], color="ink", r=1.4)
    c.polygon([(MIDDLE - WIDTH / 2, FRONT), (MIDDLE + WIDTH / 2, FRONT), (MIDDLE + WIDTH / 2, FRONT + 16), (MIDDLE - WIDTH / 2, FRONT + 16)],
              fill="white", color=BACKWAY, width=1.0, dash="dashed")
    c.text((MIDDLE, FRONT + 8), "box?", pos="center", color=BACKWAY)
    c.text((BOARD / 2, -1.5), "20 marks, 60 cm", pos="below", gap=3)
