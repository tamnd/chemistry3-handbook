"""B2, Chapter 7, fig:cit-map. The map of metabolism with the round place in colour."""

from _b2_map import HEIGHT, WIDTH, Map
from chb.figlib import figure

from _b2 import page


@figure("b2-07-map-the-circle", size=(WIDTH, HEIGHT), kind="map",
        alt="The map of metabolism. The street from pyruvate to the acetyl group and the round place, the citric acid cycle, are in strong colour, with carbon dioxide leaving at both. The streets of the earlier chapters, from food to pyruvate and to lactate and alcohol, are thin and dark. All others are pale. The mark of the reader stands at the round place.")
def draw(c):
    page(c, WIDTH, HEIGHT)
    Map(c, lit=("to-acetyl", "circle"), seen=("food", "glycolysis", "fermentation"), here="circle")
