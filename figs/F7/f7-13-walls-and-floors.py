"""F7, Chapter 13, fig:wlp-walls. Eight patterns of a town."""

from _f7_13 import TURN, cloth, floor, page

from chb.figlib import FULL, figure


@figure("f7-13-walls-and-floors", size=(FULL, 2.55), kind="drawing",
        alt="Eight framed patterns that go on beyond their frames: a brick wall, a chessboard, a honeycomb, a floor of octagons and small squares, a herringbone pavement, a floor of three kinds of rhombs that looks like cubes, a wooden fence, and a cloth with small windmills.")
def f(c):
    page(c, FULL, 2.55)
    names = ("brick wall", "chessboard", "honeycomb", "kitchen floor", "pavement", "blocks", "fence", "cloth")
    sizes = {"bricks": 1.0, "chess": 0.5, "honeycomb": 0.36, "octagons": 0.45, "herringbone": 0.36, "blocks": 0.45, "fence": 0.8}
    for k, what in enumerate((*sizes, "windmills")):
        x, y = 0.15 + 3.36 * (k % 4), 3.75 - 3.2 * (k // 4)
        box = (x, y, x + 3.08, y + 2.45)
        if what == "windmills":
            cloth(c, "p4", box, 0.92, origin=(x + 0.3, y + 0.28), shape=[(0, 0), (1, 0.1), (0.75, 0.55)], at=(0.03, 0.02), size=0.42)
        else:
            floor(c, what, box, sizes[what], origin=(x + 0.1, y + 0.1), ground="#EEF1F5" if what != "fence" else None, width=0.5)
        c.text((x + 1.54, y - 0.25), names[k], size="small")
