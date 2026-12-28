"""T3, Chapter 5, fig:cbr-check-family. Three jobs from invented plants."""

from _t3 import GREY, box, page

from chb.figlib import figure


@figure("t3-05-check-choose-a-family", size=(5.3, 2.1), kind="story",
     alt="Three cards. A: gases go in and come out at 400 degrees Celsius, day and night, by the million tonnes. B: in water at 35 degrees Celsius, and only one of two mirror forms is wanted. C: in a liquid at 80 degrees Celsius, one of three similar places in the molecule must react, and the product boils off easily.")
def jobs(c):
    page(c, 5.3, 2.1)
    for i, t in enumerate((["A", "Gases go in and out", "at 400 °C, day and", "night, by the", "million tonnes."], ["B", "In water at 35 °C.", "Only one of two", "mirror forms", "is wanted."],
                           ["C", "In a liquid. One of three", "similar places must react.", "The product boils", "off easily."])):
        box(c, 2.4 + 4.33 * i, 2.7, 4.15, 3.2, t, GREY, line=0.55)
