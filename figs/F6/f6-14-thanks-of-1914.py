"""F6, Chapter 14, fig:wim-thanks. The samples of lead in the paper of Richards and Lembert, with the givers and an empty column."""

from _f6_14 import FULL, SLIP, W, box, figure, page, table

ROWS = (("carnotite", "Colorado", "Fajans", "206.59"), ("pitchblende", "Cornwall", "Ramsay", "206.86"), ("thorianite", "Ceylon", "Boltwood", "206.82"), ("pitchblende", "Joachimsthal", "Fajans", "206.57"),
        ("uraninite", "North Carolina", "Gleditsch", "206.40"))


@figure("f6-14-thanks-of-1914", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="A table with five samples. Carnotite, Colorado, given by Fajans, 206.59. Pitchblende, Cornwall, Ramsay, 206.86. Thorianite, Ceylon, Boltwood, 206.82. Pitchblende, Joachimsthal, Fajans, 206.57. Uraninite, North Carolina, Gleditsch, 206.40. The last column, broken out of the rock by, is empty.")
def thanks(c):
    page(c, FULL, 1.6)
    low = table(c, 0.05, 3.95, (2.3, 2.7, 2.3, 2.8, W - 10.2), ("ore", "place", "given by", "weight of lead", "broken out by"), [(*r, "") for r in ROWS], lead=0.6)
    box(c, 10.25, low + 0.08, W - 0.1, 3.27, SLIP, None, 1.5, "dashed")


