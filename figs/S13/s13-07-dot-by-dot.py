"""S13, Chapter 7, fig:roo-dot-by-dot. Two runs of looks at hydrogen, each stopped after 100 and after 3000 looks. On the web the
reader adds the looks (interactive/dot-by-dot)."""

from _s13 import page
from _s13_07 import field, looks, speckle, spot

from chb.figlib import FULL, figure


@figure("s13-07-dot-by-dot", size=(FULL, 2.95), kind="drawing",
        alt="Four square frames in two rows. In the left column are 100 dots from two runs, and the two patterns differ. In the "
            "right column are 3000 dots from the same two runs, and the two clouds look the same: thick in the middle, thin outside.")
def runs(c):
    page(c, FULL, 2.95)
    w, s = 3.25, 6.6
    for row, seed in enumerate((12, 9001)):
        dots = [(y, z) for _, y, z in looks(3000, seed) if max(abs(y), abs(z)) < 0.235]
        y0 = 3.95 - 3.4 * row
        c.text((0.2, y0 + w / 2), ("first run", "second run")[row], pos="right")
        for k, n in enumerate((100, 3000)):
            x = 3.0 + 4.0 * k
            field(c, x, y0, w, w)
            speckle(c, ((x + w / 2 + s * a, y0 + w / 2 + s * b) for a, b in dots[:n]), size=(1.9, 0.9)[k])
            spot(c, x + w / 2, y0 + w / 2, 0.06)
    c.text((3.0 + w / 2, 0.25), "100 looks", pos="center")
    c.text((7.0 + w / 2, 0.25), "3000 looks", pos="center")
    c.text((10.6, 5.55), "The dots differ.", pos="right", size="footnotesize")
    c.text((10.6, 2.15), "The cloud stays.", pos="right", size="footnotesize")
