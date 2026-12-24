"""S15, Chapter 11, fig:bur-water-in-a-burette. A photograph of a part of a burette with water."""

from _s15 import page

from chb.figlib import figure, photo

SIZE = (2.6, 3.5)


@figure("s15-11-water-in-a-burette", size=SIZE, kind="photograph",
        alt="A photograph of a glass tube with brown lines and the numbers 20, 21 and 22 from top to bottom. The curved surface of the water has its lowest point a hair above the ring for 21. The ring for 21 looks like one straight line, and the rings for 20 and 22 look like bows.")
def f(c):
    page(c, *SIZE)
    photo.show(c, photo.read("photos/water-in-a-burette"), width=6.3, at=(0.15, 8.65), credit=False)
