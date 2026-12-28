from _p8_04 import COAT, FULL, GREY, MARK, METAL, WOOD, body, figure, page, quad, random, words

COLOURS = "real"


@figure("p8-04-problem-three-lids", size=(FULL, 1.75), kind="drawing",
        alt="Three equal flat drops with brown grains on a table, cut from the side. A has no lid. Over B hangs a lid that is open only above the "
            "rim of the drop, at the left and at the right. Over C hangs a lid that is open only above the middle.")
def lids(c):
    page(c, FULL, 1.75)
    w, h, y = 1.6, 0.75, 1.1
    for k, name in enumerate("ABC"):
        x = 2.3 + 4.43 * k
        quad(c, x - 2.05, y - 0.3, x + 2.05, y, WOOD, 0.55)
        body(c, [(x + w * (i / 30 - 1), y + h * (1 - (i / 30 - 1) ** 2)) for i in range(61)])
        rnd = random.Random(6)
        for i in range(22):
            q = 0.86 * (2 * (i + 0.5) / 22 - 1)
            c.circle((x + w * q, y + 0.08 + rnd.random() * max(0.0, h * (1 - q * q) - 0.18)), 0.055, fill=COAT, color=None, layer=MARK)
        z = y + h + 0.3
        for s, e in ((), ((-2.05, -1.62), (-1.38, 1.38), (1.62, 2.05)), ((-2.05, -0.13), (0.13, 2.05)))[k]:
            quad(c, x + s, z, x + e, z + 0.14, METAL, 0, MARK)
        for q in ((), (-1.5, 1.5), (0,))[k]:
            words(c, x + q, z + 0.5, "hole", colour=GREY)
        words(c, x, 0.38, name)
        if k:
            words(c, x + (0 if k == 1 else 1.3), z + 0.5, "lid", colour=GREY)
        else:
            words(c, x, z + 0.5, "open", colour=GREY)
