"""F6, Chapter 11, fig:irb-spectra. Moseley's photographs of the X-ray lines of ten samples, 1913, with their source."""

from _f6_11 import FULL, GREY, INK, SOURCE, arrow, figure, say

from chb.figlib import photo

STAIRS = photo.read("photos/moseley-staircase-1913")


@figure("f6-11-spectra-of-1913", size=(FULL, 3.55), aspect="auto", kind="photograph",
        alt="A photograph with ten white strips on black, one under the other: calcium, titanium, vanadium, chromium, manganese, iron, cobalt, nickel, copper and brass. In each strip stand two dark lines, and from strip to strip both move to the left. "
            "Between calcium and titanium the step is larger than elsewhere. The strip of brass has four lines.")
def stairs(c):
    c.view(0, 13.46, -9.0, 0)
    photo.show(c, STAIRS, width=6.3, at=(3.2, 0), bar=False, credit=False)
    say(c, 3.0, -1.0, ["a large step:", "one metal", "is missing"], pos="left", color=SOURCE)
    say(c, 3.0, -6.55, ["nickel comes", "after cobalt"], pos="left", color=SOURCE)
    say(c, 3.0, -7.65, ["copper and zinc", "in one sample"], pos="left", color=SOURCE)
    arrow(c, (9.75, -4.0), (12.2, -4.0), GREY, 1.3)
    say(c, 9.75, -4.45, "longer waves", pos="right", color=GREY)
    say(c, 3.2, -8.5, "Photograph: Henry Moseley, 1913, public domain", pos="right", color=GREY)
