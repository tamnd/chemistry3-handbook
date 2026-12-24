"""I2, Chapter 4, fig:cfs-opening. Blue copper sulfate, the white one, and water on the white one."""

from _i2_04 import page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-04-opening-blue-and-white", size=(FULL, 1.75), aspect="auto", kind="photograph",
        alt="Three photographs. Left: bright blue lumps and powder. Middle: a white powder in a jar. Right: a watch glass with a grey-white powder; "
            "in the middle, where water fell on it, it is bright blue.")
def opening_blue_and_white(c):
    page(c, FULL, 1.75)
    x, high = 0.3, 3.2
    for name, one, two in (("blue", "blue copper sulfate", "with water in the crystal"), ("white", "white copper sulfate", "no water in it"),
                           ("drop-of-water", "water on the white one", "the wet place is blue")):
        p = photo.read("photos/copper-sulfate-" + name)
        wide = high * p.width / p.height
        photo.show(c, p, wide, at=(x, 4.3), bar=False, credit=False)
        c.text((x + wide / 2, 0.75), r"\strut " + one, gap=0)
        c.text((x + wide / 2, 0.3), r"\strut " + two, gap=0, color="muted")
        x += wide + 0.18
