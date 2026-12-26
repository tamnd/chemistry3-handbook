"""F6, Chapter 11, fig:irb-horovitz. Stefanie Horovitz in a laboratory, 1915, a photograph with its source."""

from _f6_11 import FULL, GREY, figure, say

from chb.figlib import photo

BENCH = photo.read("photos/horovitz-1915")


@figure("f6-11-horovitz-at-the-bench", size=(0.8 * 5.3, 3.3), aspect="auto", kind="photograph",
        alt="A photograph in shades of grey. A young woman with dark hair in a dark dress sits at a table in a laboratory. Beside her stand glass vessels with lids. On the photograph is written: Stefanie Horovitz, Nov. 1915.")
def bench(c):
    photo.show(c, BENCH, width=10.5, bar=False, credit=False)
    say(c, 0, -8.05, "Photograph: unknown photographer, November 1915, public domain", pos="right", color=GREY)
