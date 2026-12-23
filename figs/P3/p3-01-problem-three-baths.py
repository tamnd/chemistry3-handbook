"""P3, Chapter 1, fig:zer-problem-three-baths. One thermometer with a steel probe and three portions of tea."""

from _p3 import STRUT, page, tint
from _p3_01 import STEEL, cup, display

from chb.figlib import FULL, figure

W, H = FULL, 2.6
TEA = "#B7791F"


@figure("p3-01-problem-three-baths", size=(W, H), kind="apparatus",
        alt="Three portions of tea of 80 degrees Celsius, each with the same thermometer in it: 5 grams in a small egg cup, 50 grams in a cup and 500 grams in a pot. The display shows a question mark. "
            "The probe is steel of 30 grams and had 20 degrees before.")
def baths(c):
    page(c, W, H)
    y = 1.05
    for x, w, h, level, words in ((1.9, 0.75, 0.6, 0.5, "5 g"), (6.0, 1.6, 1.3, 0.6, "50 g"), (10.7, 3.4, 2.3, 0.78, "500 g")):
        if words == "500 g":
            c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], fill=tint(TEA, 0.6), color=None)
            c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], color="ink", width=1.5)
            for s in (-1, 1):
                c.path([(x + s * w / 2, y + 1.9), (x + s * (w / 2 + 0.4), y + 1.9), (x + s * (w / 2 + 0.4), y + 1.5), (x + s * w / 2, y + 1.5)], color="ink", width=1.2)
        else:
            cup(c, x, y, w, h, liquid=TEA, level=level, handle=words == "50 g")
        foot = y + 0.1
        c.polygon([(x - 0.07, foot + 0.12), (x, foot), (x + 0.07, foot + 0.12), (x + 0.07, 4.2), (x - 0.07, 4.2)], fill=tint(STEEL, 0.5), color=STEEL, width=0.8)
        display(c, x, 4.5, "? °C")
        c.text((x, 0.55), STRUT + words + " of tea, 80 °C")
    c.text((6.73, 5.75), STRUT + "the same probe each time: 30 g of steel, 20 °C before")
