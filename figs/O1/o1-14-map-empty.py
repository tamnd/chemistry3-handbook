"""O1, Chapter 14, fig:map-empty. The nine families as points, without an arrow."""

from _o1_14 import page, the_map

from chb.figlib import FULL, figure

H = 3.55


@figure("o1-14-map-empty", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Ten boxes with no arrows between them. On top stands alkyne. In the middle row stand alkane, alkene and the family "
            "with C=O, and epoxide a little lower. Below stand the leaf with N, S or CN, haloalkane and alcohol. At the foot "
            "stand diene and ether.")
def map_empty(c):
    page(c, FULL, H)
    the_map(c, lambda n: None, y0=0.05, arrows=False)
