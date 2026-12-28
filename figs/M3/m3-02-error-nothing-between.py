"""M3, Chapter 2, Wrong ideas. The empty middle and the filled one."""

# names
from _m3 import GREY, RIGHT, WRONG, cross, hook, page, rect, says, words
from _m3_02 import window

from chb.figlib import FULL, figure, tint
# end

H = 2.55


@figure("m3-02-error-nothing-between", size=(FULL, H), kind="drawing",
        alt="Two rows of pictures. In the upper row a spoon, an empty field with a question mark and an atom, with a red cross. In the lower row a spoon, a net of grains, a small round guest, rows of atoms at a border and the cells, with a green hook.")
def draw(c):
    page(c, FULL, H)
    S = 2.0
    for y, name in ((3.85, "wrong"), (1.05, "better")):
        words(c, 0.75, y + 0.65, name)
    cross(c, 0.75, 5.25)
    hook(c, 0.75, 2.45)
    for x, y, k in ((1.6, 3.85, 0), (11.0, 3.85, 8), (1.6, 1.05, 0), (3.95, 1.05, 3), (6.3, 1.05, 5), (8.65, 1.05, 7), (11.0, 1.05, 8)):
        window(c, k, x, y, S, small=False)
    rect(c, 3.95, 3.85, 10.65, 3.85 + S, colour=GREY, width=1.0, dash="dashed", fill=tint(GREY, 0.9))
    words(c, 7.3, 4.85, ["smooth steel, nothing else?"], colour="mutedtext")
    for x, w in ((2.6, "spoon"), (4.95, "grains"), (7.3, "a guest"), (9.65, "a border"), (12.0, "cells")):
        words(c, x, 0.77, w, colour="mutedtext")
    for x, w in ((2.6, "spoon"), (12.0, "cells")):
        words(c, x, 3.57, w, colour="mutedtext")
    says(c, 13.35, 0.25, "drawn")
