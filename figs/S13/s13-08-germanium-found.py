"""S13, Chapter 8, fig:men-germanium-found. The piece of germanium in the frame of the opening figure."""

from chb.figlib import figure, photo


@figure("s13-08-germanium-found", size=(3.3, 3.3), kind="photograph",
        alt="A photograph of a silvery grey lump with a shining, uneven face, in the same double frame that was empty at the beginning of "
            "the chapter.")
def found(c):
    photo.show(c, photo.read("photos/germanium-piece"), width=6.9, bar=False, credit=False)
    for d, w in ((0.1, 0.8), (0.4, 2.0)):
        c.path([(-d, d), (6.9 + d, d), (6.9 + d, -6.9 - d), (-d, -6.9 - d)], closed=True, color="#7C2D12", width=w)
