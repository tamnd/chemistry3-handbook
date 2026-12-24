"""I2, Chapter 1, fig:wer-two-men. The two men of the dispute."""

from _i2_01 import page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("i2-01-two-men", size=(FULL, 2.05), aspect="auto", kind="photograph",
        alt="Two portraits side by side. Left a painting: an old man with white hair and a beard, in a black coat, stands and looks to the side, "
            "one hand on a rail. Right a grey photograph: a man of about fifty with dark hair and a large moustache, in a dark coat.")
def two_men(c):
    page(c, FULL, 2.05)
    left = photo.show(c, photo.read("photos/jorgensen-vedel-1908"), 3.4, at=(1.2, 5.1), bar=False, credit=False)
    high = left.photo.height * left.k
    man = photo.read("photos/werner-about-1915")
    photo.show(c, man, high * man.width / man.height, at=(7.6, 5.1), bar=False, credit=False)
    c.text((2.9, 0.75), r"\strut Sophus Mads Jørgensen", gap=0)
    c.text((2.9, 0.28), r"\strut painted in 1908", gap=0, color="muted")
    c.text((8.9, 0.75), r"\strut Alfred Werner", gap=0)
    c.text((8.9, 0.28), r"\strut about 1915", gap=0, color="muted")
