"""S15, Chapter 3, fig:tbl-beaker-with-one-mole. A photograph of one mole each of sugar, copper sulfate, salt and water."""

from _s15 import page

from chb.figlib import FULL, figure, photo


@figure("s15-03-beaker-with-one-mole", size=(FULL, 3.05), kind="photograph", aspect="auto",
        alt="A photograph of four glass beakers on a table. From left to right: white sugar that nearly fills its beaker, blue crystals of copper sulfate, white salt, and a little water. Each has a label in Italian.")
def f(c):
    page(c, FULL, 3.05)
    picture = photo.read("photos/one-mole-in-beakers")
    photo.show(c, picture, 12.2, at=(0.63, 7.65), credit=False)
    c.text((0.63, 0.4), f"{picture.record['author']}, {picture.record['licence']}", pos="right", gap=0, color="muted")
