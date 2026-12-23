"""E1, Chapter 7, fig:bak-three-ways-to-lift. A table: yeast, baking powder and beaten egg white."""

from _e1_07 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 1.38
ROWS = [["yeast", "carbon dioxide from sugar", "hours", "gluten"],
        ["baking powder", "carbon dioxide from an acid and a base", "minutes", "a thick batter"],
        ["beaten egg white", "the air of the kitchen", "minutes, with a whisk", "egg protein"]]


@figure("e1-07-three-ways-to-lift", size=(FULL, H), kind="graph",
        alt="A table with three rows. Yeast: carbon dioxide from sugar, takes hours, the wall is gluten. Baking powder: carbon dioxide from an acid and a base, takes minutes, "
            "the wall is a thick batter. Beaten egg white: air of the kitchen, it takes some minutes with a whisk, the wall is protein of the egg.")
def three_ways(c):
    page(c, FULL, H, 0.69)
    Table(c, ROWS, head=["what lifts", "the gas", "time", "the wall"], widths=(2.45, 5.27, 3.15, 2.33), height=0.85, at=(0.03, 4.1), align=("left", "left", "left", "left"), pad=0.12)
