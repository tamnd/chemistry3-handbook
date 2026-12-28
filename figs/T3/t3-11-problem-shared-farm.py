"""T3, Chapter 11, fig:fpr-farm. One farm, two products, invented numbers."""

from _t3 import MASS, arrow, box, page, says, words
from _t3_11 import PAPER, table

from chb.figlib import figure


@figure("t3-11-problem-shared-farm", size=(5.3, 3.0), kind="drawing",
        alt="A box: the farm with its cows, 12 tonnes of carbon dioxide equivalent in a year. Two arrows leave it: 10 000 kilograms of milk and 200 kilograms of meat. Below a table. Price of one kilogram: milk 0.40, meat 6.00. Protein in one kilogram: milk 33 grams, meat 200 grams.")
def fig(c):
    page(c, 5.3, 3.0)
    box(c, 3.0, 5.9, 4.6, 1.4, ["the farm with its cows", "12 t CO$_2$e in one year"], strong=True)
    for y, name, ink in ((6.4, "10,000 kg of milk", MASS), (5.4, "200 kg of meat", PAPER)):
        arrow(c, [(5.5, y), (7.6, y)], colour=ink)
        words(c, 7.8, y, name, pos="right")
    table(c, 1.2, 3.7, (6.2, 2.4, 2.4), [("for one kilogram", "milk", "meat"), ("price", "0.40", "6.00"), ("protein, g", "33", "200")], step=0.8)
    says(c, 13.2, 0.5, "invented farm")
