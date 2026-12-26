"""F7, Chapter 3, fig:fbd-click. A closed lighter for a gas stove, with three words for its parts."""

from _f7 import page

from chb.figlib import FULL, figure, photo


@figure("f7-03-opening-click-of-a-lighter", size=(FULL, 1.95), kind="photograph",
        alt="Photograph of a long lighter for a gas stove, lying on a white ground. It has a dark handle, an orange button and a metal tube. Three words with lines: the button, the ceramic somewhere in the handle, the tip where the spark jumps.")
def lighter(c):
    page(c, FULL, 1.95)
    p = photo.read("photos/gas-lighter")
    w = 13.0
    photo.show(c, p, width=w, at=(0.23, 4.0), bar=False, credit=False)
    for x, y, words, foot in ((4.7, 4.55, "the button", 3.62), (12.2, 4.55, "the spark jumps at the tip", 2.0), (3.2, 0.35, "the hammer and the ceramic are inside", 1.35)):
        side = -1.9 if x > 12 else 0
        c.text((x + side, y), words, size="small")
        c.segment((x, y - 0.25 if y > 2 else y + 0.25), (x, foot), color="ink", width=0.9)
