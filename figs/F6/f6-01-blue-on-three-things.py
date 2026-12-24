"""F6, Chapter 1, fig:fcm-blue-things. Three things of Egyptian blue in the Metropolitan Museum of Art, New York."""

from _f6_01 import FULL, GREY, figure, page, say

from chb.figlib import photo

COLOURS = "real"
THINGS = (("lion", "a lion, 6.5 cm long", "about 1981 to 1640 BCE"), ("juglet", "a small jug, 9 cm high", "about 1750 to 1640 BCE"),
          ("armlet", "an arm ring, 9.9 cm wide", "about 1479 to 1425 BCE"))


@figure("f6-01-blue-on-three-things", size=(FULL, 2.2), aspect="auto", kind="photograph",
        alt="Three photographs of things of Egyptian blue. A small lion that lies down, a jug with one handle on a stand, and a plain ring for the arm. All three have the same light blue, "
            "with brown spots where the surface has changed.")
def things(c):
    page(c, FULL, 2.2)
    for k, (name, what, when) in enumerate(THINGS):
        x = 0.12 + 4.42 * k
        photo.show(c, photo.read(f"photos/egyptian-blue-{name}"), 4.25, (x, 5.55), credit=False)
        say(c, x + 2.12, 0.78, what)
        say(c, x + 2.12, 0.32, when, color=GREY)
