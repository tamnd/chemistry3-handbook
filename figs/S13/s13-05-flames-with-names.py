"""S13, Chapter 5, fig:fla-flames-with-names. The seven flames again, with the metal in each salt and the name of the colour."""

from _s13 import page

from chb.figlib import FULL, figure, photo


@figure("s13-05-flames-with-names", size=(FULL, 2.25), kind="photograph",
        alt="The seven flames in a row with names. Lithium is crimson, sodium is yellow, potassium is lilac, calcium is orange, strontium is red, barium is pale green and copper is green.")
def named(c):
    page(c, FULL, 2.25)
    row = ((photo.read("photos/flame-lithium"), "lithium", "crimson"), (photo.read("photos/flame-sodium"), "sodium", "yellow"),
           (photo.read("photos/flame-potassium"), "potassium", "lilac"), (photo.read("photos/flame-calcium"), "calcium", "orange"),
           (photo.read("photos/flame-strontium"), "strontium", "red"), (photo.read("photos/flame-barium"), "barium", "pale green"),
           (photo.read("photos/flame-copper-sulfate"), "copper", "green"))
    step = 2.54 * FULL / 7
    for i, (img, metal, word) in enumerate(row):
        photo.show(c, img, step - 0.1, at=(i * step, 5.58), credit=False)
        x = (i + 0.5) * step - 0.05
        c.text((x, 1.15), rf"\strut \textbf{{{metal}}}", gap=0)
        c.text((x, 0.72), rf"\strut {word}", gap=0)
    c.text((0, 0.3), "Photographs: S k y r, Wikimedia Commons, CC BY 4.0, cut to the flame", pos="right", gap=0, size="small", color="mutedtext")
