"""O1, Chapter 10, fig:alk-opening. Two photographs with one gas behind them: a ripe avocado and doors of banana rooms."""

from _o1 import page

from chb.figlib import FULL, figure, photo

H, W = 2.2, 6.6


@figure("o1-10-opening-avocado", size=(FULL, H), kind="photograph",
        alt="Left: two halves of a ripe avocado on a white plate, one with the round brown stone. Right: a long corridor in a "
            "market hall with tall brown wooden doors that have the numbers 23 and 22.")
def opening(c):
    page(c, FULL, H)
    photo.show(c, photo.read("photos/avocado-halves"), W, at=(0.0, 5.58), credit=False)
    photo.show(c, photo.read("photos/banana-ripening-doors"), W, at=(13.46 - W, 5.58), credit=False)
