"""F6, Chapter 10, fig:dye-samples. Two pieces of printed cotton from page 83 of a book of 1876, photographs of the scan."""

from _f6_10 import FULL, GREY, bold, figure, page, say

from chb.figlib import photo

BEFORE, AFTER = photo.read("photos/madder-style-after-dyeing-1876"), photo.read("photos/madder-style-cleared-1876")


@figure("f6-10-samples-of-1876", size=(FULL, 2.05), aspect="auto", kind="photograph",
        alt="Two pieces of printed cotton with dotted stripes and small red and black ornaments. On the left piece the ground is brownish and the red leans to orange. On the right piece the ground is white, the stripes are violet grey and the red is pink and dark red.")
def samples(c):
    page(c, FULL, 2.05)
    photo.show(c, BEFORE, width=6.55, at=(0.0, 4.65), bar=False, credit=False)
    photo.show(c, AFTER, width=6.55, at=(6.9, 4.65), bar=False, credit=False)
    say(c, 3.27, 4.93, bold("after the dye bath"))
    say(c, 10.17, 4.93, bold("after the washing"))
    say(c, 0, 0.3, "Photographs: scan of Crace-Calvert, 1876, page 83, Internet Archive, public domain", pos="right", color=GREY)
