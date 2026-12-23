"""E1, Chapter 9, fig:scl-kinds-of-dirt. Five kinds of dirt, and what takes each of them."""

from _e1 import page

from chb.figlib import FULL, figure
from chb.figlib.table import Table

ROWS = [["stone", "pale and hard, where water boils or dries", "an acid"],
        ["rust", "brown, below a drip or where iron stood", "a chelator, often in an acid"],
        ["fat", "water rolls off it in drops", "a surfactant; if it is burnt, a base"],
        ["colour", "flat in the threads, nothing to scratch", "a bleach, if the cloth can stand it"],
        ["germs", "nothing to see at all", "first clean, then a disinfectant"]]


@figure("e1-09-stain-by-kind", size=(FULL, 1.55), kind="graph",
        alt="A table with five kinds of dirt. Stone is pale and hard, and an acid takes it. Rust is brown, and a chelator takes it. Water rolls off "
            "fat, and a surfactant takes it. Colour sits flat in the threads, and a bleach takes it. Germs are not seen: first clean, then "
            "use a disinfectant.")
def kinds(c):
    page(c, FULL, 1.55)
    Table(c, ROWS, head=["kind of dirt", "how you know it", "what takes it"], widths=(1.9, 5.75, 5.3), height=0.6, at=(0.03, 3.8), align="left", pad=0.12)
