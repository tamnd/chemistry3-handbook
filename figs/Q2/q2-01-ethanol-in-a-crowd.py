"""Q2, Chapter 1, fig:pln-crowd. One ethanol molecule with neighbours at its O-H group, and the same molecule in empty space."""
from _q2_01 import BLUE, ETHANOL, FULL, card, ethanol, figure, lines, middle, page, tint


@figure("q2-01-ethanol-in-a-crowd", size=(FULL, 2.7), kind="particles",
        alt="Two panels. Left, one ethanol molecule in the middle of six others. Two dashed blue lines lead from its O-H group to an oxygen atom and to a hydrogen atom of neighbours. "
            "Right, the same molecule in an empty frame, with nothing around it.")
def crowd(c):
    page(c, FULL, 2.7)
    card(c, 0.15, 0.7, 6.55, 6.7, color="muted", fill=tint("#3B82F6", 0.9))
    card(c, 6.95, 0.7, 13.3, 6.7, color="muted")
    lines(c, 3.35, 0.35, "in the liquid", color="muted")
    lines(c, 10.1, 0.35, "in the model", color="muted")
    def put(at, turn, tilt, twist, s=0.6):
        return middle(c, ETHANOL, turn, tilt, s, at, ethanol(twist))
    me = put((2.75, 3.75), 10, 12, 0)
    right = put((5.45, 4.3), 185, 15, 120, 0.5)
    left = put((4.35, 1.75), 185, 15, 0, 0.5)
    for at, turn, tilt, twist in (((1.2, 5.85), 60, 30, 120), ((3.65, 5.95), 340, 10, 120), ((1.45, 1.65), 250, 40, 0)):
        put(at, turn, tilt, twist, 0.42)
    put((10.1, 3.75), 10, 12, 0)
    c.segment(me[8] + (0.12, 0.02), right[2] + (-0.15, -0.03), color=BLUE, width=1.8, dash="dashed")
    c.segment(me[2] + (0.03, -0.2), left[8] + (0, 0.12), color=BLUE, width=1.8, dash="dashed")
