"""S2, Chapter 8, fig:six-four-photos. Four crystals that Wilson Bentley photographed."""

from _s2 import Art, box, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("s2-08-four-photos", size=(FULL, 3.55), kind="photograph",
        alt="Four old photographs of snow crystals on black. A: a plate with six corners. B: a wide crystal with six short round arms. C: a "
            "star with six pointed arms, and one of them is longer. D: a crystal like a fern, with arms of different length.")
def four_photos(c):
    page(c, FULL, 3.55)
    a = Art(c)
    for k, (name, w, dy) in enumerate((("snow-plate-869", 4.1, 0.22), ("snow-star-814", 4.55, 0.1), ("snow-star-785", 4.2, 0.12), ("snow-star-565", 5.4, 0.2))):
        x, y = 0.05 + 6.8 * (k % 2), 4.95 - 4.2 * (k // 2)
        a.shape(box(x, y, x + 6.56, y + 4.02, 0.25), "#000000", None)
        photo.show(c, photo.read(f"photos/{name}"), w, (x + 3.6 - w / 2, y + 4.02 - dy), credit=False)
        c.text((x + 0.42, y + 3.6), rf"\textbf{{{'ABCD'[k]}}}", size="LARGE", color="white")
    c.text((0.05, 0.32), "Photographs: Wilson Bentley, printed in 1902, public domain, cut to the crystals", pos="right", gap=0, size="small")
