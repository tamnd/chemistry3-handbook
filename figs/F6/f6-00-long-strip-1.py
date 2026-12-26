"""F6, front matter, fig:f6-long-strip-1. From 7000 BCE to the first century, with the words and the dates of the chapters."""

from _f6_00 import FULL, H, draw, figure

EUROPE = [
    (-5000, "about 5000 BCE", "copper is smelted at Belovode, in today's Serbia", 1),
    (-40, "First century BCE", "the Roman builder Vitruvius writes how blue is made", 1),
]
OTHERS = [
    (-6850, "9000 to 8700 years ago", "beer in vessels, Qiaotou, China", 1),
    (-4500, "Fifth millennium BCE", "pots at Esh-Shaheinab, Sudan", 1),
    (-3250, "about 3250 BCE", "the oldest Egyptian blue so far", 1),
    (-3000, "about 3000 BCE", "beer in pots at Mijiaya, China", 1),
    (-1500, "16th to 14th century BCE", "moulds for bronze, Zhengzhou", 1),
    (-1230, "about 1230 BCE", "Tapputi-belet-ekallim, maker of perfume, Assur", 1),
    (-1000, "about 1000 BCE", "copper slag in the Timna Valley", 1),
    (-405, "about 430 and 380 BCE", "wood in the mines of Zawar, India", 1),
    (-300, "about 300 BCE", "steel at Kodumanal, India", 1),
]


@figure("f6-00-long-strip-1", size=(FULL, H), aspect="auto", kind="story",
        alt=("A time line that runs down, from 7000 BCE to the first century, with Europe on the left and other places on the right. "
             "Left: about 5000 BCE, First century BCE. Right: 9000 to 8700 years ago, Fifth millennium BCE, about 3250 BCE, about 3000 "
             "BCE, 16th to 14th century BCE, about 1230 BCE, about 1000 BCE, about 430 and 380 BCE, about 300 BCE."))
def strip(c):
    draw(c, -7000, 100, (-7000, -6000, -5000, -4000, -3000, -2000, -1000, 1), EUROPE, OTHERS)
