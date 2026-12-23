"""O1, Chapter 11, fig:cjg-ethyne-turn. Ethane, ethene and ethyne with their pi clouds: the still picture of a figure to turn."""

from _o1_11 import FIRST, SECOND, clouds, mol, page, words

from chb.figlib import FULL, figure

H = 2.05
COLOURS = "real"
CLOUDS = {"ethane": [], "ethene": [(1, 2, (0, 1, 0), FIRST)], "ethyne": [(2, 1, (0, 1, 0), FIRST), (2, 1, (0, 0, 1), SECOND)]}


@figure("o1-11-ethyne-turn", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three molecules in space. Ethane has no cloud, ethene has one cloud above and below its plane, and ethyne has two clouds "
            "round a straight rod.")
def turn(c):
    page(c, FULL, H)
    for x, name, text in ((2.2, "ethane", "no cloud"), (6.7, "ethene", "one cloud"), (11.2, "ethyne", "two clouds")):
        clouds(c, mol(name), CLOUDS[name], turn=24, tilt=18, scale=0.95, at=(x, 3.05))
        words(c, x, 0.45, f"{name}, {text}")
