from _p8 import EDGE, GREY, REPEL, STRUT, WATER, page, tint
from _p8_curve import arc, bubble

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-two-faces-or-one", size=(FULL, 2.7), kind="drawing",
        alt="Three balls. A blue drop in air has one face and 2 gamma over r. A ball of gas in blue water has one face and 2 gamma "
            "over r. A soap bubble has air inside and outside, a film between, two faces and 4 gamma over r.")
def faces(c):
    page(c, FULL, 2.7)
    y, r = 4.0, 1.2
    c.circle((2.3, y), r, color=EDGE, width=1.6, fill=tint(WATER, 0.6), layer=FILL)
    c.polygon([(4.75, y - 1.7), (8.65, y - 1.7), (8.65, y + 1.7), (4.75, y + 1.7)], fill=tint(WATER, 0.6), color=None, layer=BACK)
    c.circle((6.7, y), r, color=EDGE, width=1.6, fill="white", layer=FILL)
    bubble(c, 11.1, y, r, 0.2)
    c.text((2.3, y), "water")
    c.text((6.7, y), "gas")
    c.text((11.1, y), "gas")
    c.text((6.7, y + 1.42), "water", size="small")
    for x, marks in ((2.3, (r,)), (6.7, (r,)), (11.1, (r, r - 0.2))):
        for n, m in enumerate(marks):
            p = arc(x, y, m, -45 - 32 * n, 0)[0]
            c.circle(p, 0.17, color=REPEL, width=0.8, fill="white", layer=MARK)
            c.text(p, str(n + 1), size="small", color=REPEL)
    for x, name, count, law in ((2.3, "drop in air", "one face", r"$\Delta p = 2\gamma/r$"),
                                (6.7, "bubble in water", "one face", r"$\Delta p = 2\gamma/r$"),
                                (11.1, "soap bubble in air", "two faces", r"$\Delta p = 4\gamma/r$")):
        c.text((x, y + 2.25), STRUT + name)
        c.text((x, 1.65), STRUT + count, color=GREY)
        c.text((x, 0.95), law)
