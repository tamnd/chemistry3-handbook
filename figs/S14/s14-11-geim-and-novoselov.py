"""S14, Chapter 11, fig:gia-geim-and-novoselov. The two winners of the Nobel Prize in Physics of 2010."""

from chb.figlib import WIDE, figure, photo


@figure("s14-11-geim-and-novoselov", size=(WIDE, 3.05), kind="photograph",
        alt="Photograph: two men in suits sit side by side at a table with microphones. Konstantin Novoselov is on the left, Andre Geim on the right.")
def geim_and_novoselov(c):
    photo.show(c, photo.read("photos/novoselov-geim-2010"), width=10.3, at=(0.0, 0.0), bar=False, credit=False)
