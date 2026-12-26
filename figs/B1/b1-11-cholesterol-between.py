"""B1, Chapter 11, fig:lip-cholesterol. Cholesterol between two phospholipids, all with bonds of one length."""

from _b1 import page
from _b1_11 import GREY, SEA, TAIL, Bare, Phospholipid, say, tint
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.05
B = 0.31


@figure("b1-11-cholesterol-between", size=(FULL, H), kind="structure",
        alt="Three formulas side by side with the water above. Left and right a phospholipid with its head at the top and two tails that hang down, the outer one bent. Between them cholesterol: its OH group is at the height of the ester groups, its four rings lie beside the upper part of the tails, and its short tail points down.")
def f(c):
    page(c, FULL, H)
    y = 5.05
    c.polygon([(0.1, y), (13.36, y), (13.36, 7.65), (0.1, 7.65)], color=None, fill=SEA, layer=FILL)
    c.polygon([(0.1, 0.1), (13.36, 0.1), (13.36, y), (0.1, y)], color=None, fill=tint(TAIL, 0.9), layer=FILL)
    Phospholipid(c, (4.0, y), b=B, turn=-90, width=1.1)
    Phospholipid(c, (9.1, y), b=B, turn=-90, width=1.1, flip=True)
    Bare(c, "cholesterol", (6.55, y - 0.1 - 5.15 * B), B, turn=-75, paint=lambda k: TAIL, width=1.4)
    say(c, 0.3, 7.3, "water", GREY, "right")
    say(c, 0.3, 0.45, "oil", GREY, "right")
    say(c, 6.55, 0.9, "cholesterol", TAIL)
