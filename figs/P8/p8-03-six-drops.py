from _p8_03 import STRUT, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("p8-03-six-drops", size=(FULL, 2.55), kind="photograph",
        alt="Six photographs of dark drops from the side, each with a needle from above and a mirror image below. Upper row: water on Teflon, "
            "ethylene glycol on Teflon, water on acrylic glass. Lower row: water on nylon, water on glass, ethylene glycol on glass. Blue "
            "lines touch the rims, and numbers give the angles.")
def six(c):
    page(c, FULL, 2.55)
    names = (("water on Teflon", "ethylene glycol on Teflon", "water on acrylic glass"), ("water on nylon", "water on glass", "ethylene glycol on glass"))
    photo.show(c, photo.read("photos/six-drops-from-the-side"), 13.0, (0.2, 5.95), bar=False, credit=False)
    for i in range(3):
        c.text((0.2 + 13.0 * (2 * i + 1) / 6, 6.2), STRUT + names[0][i])
        c.text((0.2 + 13.0 * (2 * i + 1) / 6, 0.25), STRUT + names[1][i])
