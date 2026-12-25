"""F6, Chapter 12, fig:brd-saltpetre-photo. Workers in a saltpetre works of Chile, about 1900."""

from _f6_12 import figure, page, photo

COLOURS = "real"


@figure("f6-12-saltpetre-of-chile", size=(2.05, 3.06), aspect="auto", kind="photograph",
        alt="An old photograph. Five men, four of them without a shirt, stand in a deep tank with rough dark walls. Two have hats, and two hold shovels. They look into the camera. Above them is the edge of the tank with a sixth person cut by the frame.")
def workers(c):
    page(c, 2.05, 3.06)
    photo.show(c, photo.read("photos/saltpetre-workers-chile"), 5.18, (0.01, 7.76), credit=False)
