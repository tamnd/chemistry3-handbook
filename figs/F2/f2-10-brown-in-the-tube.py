"""F2, Chapter 10, fig:mel-brown. A clear melt, and a brown one with bubbles."""

from _f2_10 import tube

from chb.figlib import figure

COLOURS = "real"
BROWN = "#6B3E17"


@figure("f2-10-brown-in-the-tube", size=(4.2, 2.1), panels=2, kind="drawing",
        alt="Two thin tubes. The first holds a clear melt. The second holds a brown melt with bubbles in it and a brown rim on the glass above.")
def brown(a, b):
    for c in (a, b):
        c.view(-3.0, 3.0, -0.5, 5.2)
    tube(a, 0, 0, "clear", long=4.8, melt="#C9D6DE")
    a.caption = "clear"
    tube(b, 0, 0, "clear", long=4.8, melt=BROWN)
    for x, y, r in ((-0.2, 0.55, 0.09), (0.15, 0.9, 0.12), (-0.08, 1.2, 0.07), (0.26, 0.42, 0.06), (0.22, 1.32, 0.09), (-0.26, 0.98, 0.06)):
        b.circle((x, y), r, fill="white", color=BROWN, width=0.5, n=24)
    for x, y, r in ((-0.42, 1.95, 0.07), (0.43, 2.2, 0.06), (0.42, 1.85, 0.08), (-0.43, 2.45, 0.05)):
        b.circle((x, y), r, fill=BROWN, color=None, n=16)
    b.caption = "brown, with bubbles"
