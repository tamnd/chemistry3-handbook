"""B3, Chapter 8, fig:cdn-frames. The first 25 letters of the text of insulin in its three frames. Letters from data/B3/insulin-gene."""

from _b3 import RIGHT, page
from _b3_01 import words
from _b3_08 import CODE, beads, word_strip
from _b3_strand import end
from chb.figlib import FULL, figure

TEXT = "AUGGCCCUGUGGAUGCGCCUCCUGC"


@figure("b3-08-without-commas", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="One message of 25 letters is printed three times. The frames begin at the first, the second and the third letter. The three chains below them are M A L W M R L L, W P C G C A S C and G P V D A P P.")
def without_commas(c):
    page(c, FULL, 3.0)
    for k, y in enumerate((6.9, 4.35, 1.8)):
        words(c, 0.1, y, ("first frame", "second frame", "third frame")[k], "right", RIGHT if k == 0 else "ink")
        end(c, 2.75, y, "5", "left")
        mid = word_strip(c, 2.85, y, TEXT, w=0.405, first=k, faded=tuple(range(k)) + tuple(range(k + 3 * ((25 - k) // 3), 25)), up=RIGHT if k == 0 else None)
        beads(c, mid[0], y - 0.95, "".join(CODE[TEXT[i:i + 3]] for i in range(k, 23, 3)), step=mid[1] - mid[0], r=0.33)
