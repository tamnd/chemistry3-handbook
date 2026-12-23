"""S13, Chapter 8, fig:men-table-1869. The table as it was printed in 1869."""

from chb.figlib import figure, photo


@figure("s13-08-table-1869", size=(2.9, 3.6), kind="photograph",
        alt="A printed sheet in black, with a Russian title. Under it stand six columns of symbols with numbers, from H = 1 to Pb = 207. Some places "
            "have a question mark in front of a number.")
def sheet(c):
    photo.show(c, photo.read("photos/mendeleev-table-1869"), width=7.3, bar=False, credit=False)
