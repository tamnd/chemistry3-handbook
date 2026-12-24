"""S15, Chapter 11, fig:bur-pink-that-stays. A photograph of a flask with a faint pink."""

from _s15 import page

from chb.figlib import figure, photo

SIZE = (2.6, 3.5)


@figure("s15-11-pink-that-stays", size=SIZE, kind="photograph",
        alt="A photograph of a flask on white paper, seen from the side and above. The liquid in it is pink and clear enough to see the bottom of the flask through it.")
def f(c):
    page(c, *SIZE)
    photo.show(c, photo.read("photos/faint-pink-in-a-flask"), width=6.3, at=(0.15, 8.65), credit=False)
