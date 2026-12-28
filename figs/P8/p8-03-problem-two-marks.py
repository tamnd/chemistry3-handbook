from _p8_03 import GREY, METAL, STRUT, page, tint

from chb.figlib import BACK, FILL, FULL, MAIN, MARK, figure

COLOURS = "real"


@figure("p8-03-problem-two-marks", size=(0.9 * FULL, 2.3), kind="drawing",
        alt="A strip of paper hangs with its lower end in a dish of tea. Its lower part is brown up to a front. Two pencil lines on it are "
            "marked 1 minute and 4 minutes. A ruler beside it shows that they stand 20 and 40 millimetres above the tea.")
def marks(c):
    page(c, 0.9 * FULL, 2.3)
    tea, s, y = "#8A5A2B", 0.09, 1.0               # one millimetre is 0.09 cm on the page
    c.path([(3.2, 0.3), (8.8, 0.3), (8.8, y), (3.2, y)], closed=True, color=None, fill=tint(tea, 0.55), layer=BACK)
    c.path([(3.2, 1.45), (3.2, 0.3), (8.8, 0.3), (8.8, 1.45)], color=METAL, width=1.4)
    c.segment((3.2, y), (8.8, y), color=tea, width=1.3)
    c.path([(5.4, 0.55), (6.6, 0.55), (6.6, 5.6), (5.4, 5.6)], closed=True, color=GREY, width=0.9, fill="#FBFAF6", layer=FILL)
    c.path([(5.41, 0.56), (6.59, 0.56), (6.59, y + 40 * s), (5.41, y + 40 * s)], closed=True, color=None, fill=tint(tea, 0.7), layer=FILL)
    for mm, words in ((20, "1 min"), (40, "4 min")):
        c.segment((5.4, y + mm * s), (6.6, y + mm * s), color="ink", width=1.6, layer=MARK)
        c.text((6.85, y + mm * s), STRUT + words, pos="right")
    c.segment((2.95, y), (2.95, y + 50 * s), color=METAL, width=1.0, layer=MAIN)
    for mm in range(0, 51, 5):
        c.segment((2.95 - (0.25 if mm % 10 == 0 else 0.14), y + mm * s), (2.95, y + mm * s), color=METAL, width=0.9, layer=MAIN)
        if mm % 10 == 0:
            c.text((2.6, y + mm * s), STRUT + (f"{mm} mm" if mm == 50 else f"{mm}"), pos="left")
    c.text((7.7, 0.65), STRUT + "tea")
