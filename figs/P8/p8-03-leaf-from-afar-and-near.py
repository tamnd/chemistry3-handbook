from _p8_03 import STRUT, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("p8-03-leaf-from-afar-and-near", size=(FULL, 2.15), kind="photograph",
        alt="Two pictures from an electron microscope. (b) Many steep round hills stand side by side, each about ten micrometres wide. (c) The "
            "top of one hill is covered with a felt of thin tubes.")
def leaf(c):
    page(c, FULL, 2.15)
    for x, name, bar in ((1.2, "lotus-leaf-hills", "10"), (7.0, "lotus-leaf-wax", "1")):
        photo.show(c, photo.read(f"photos/{name}"), 5.2, (x, 5.3), bar=False, credit=False)
        c.text((x + 2.6, 0.95), STRUT + f"the white bar: {bar} \u00b5m")
    c.text((6.7, 0.35), STRUT + "Photographs: H. J. Ensikat, P. Ditsche-Kuru, C. Neinhuis, W. Barthlott, CC BY 2.0", color="mutedtext")
