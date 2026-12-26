"""T1, Chapter 8, the summary: the line, the streams with two labels, the wall, the shaft, and the table that gives h."""

from _t1 import ENERGY, MASS, arrow, dotted_box, page, words
from _t1_08 import panel, two
from _t1_flowsheet import Sheet
from _t1_numbers import STEAM

from chb.figlib import FULL, figure
from chb.figlib.table import Table

H = 3.5


@figure("t1-08-summary-two-books", size=(FULL, H), kind="drawing",
        alt="A card. At the top a box with a dotted line: streams go in and out, each with its kilograms and its kilojoules, heat comes through the wall and work through the shaft. Under it the two books: mass in is mass out; heat and work are what the streams have more when they leave. Beside them a small table with the enthalpy of water and of steam at 20, 60, 100 and 180 degrees Celsius.")
def way(c):
    page(c, FULL, H)
    s = Sheet(c)
    x, y = 6.73, 6.7
    s.unit("box", x, y, "a steady box", w=3.0, h=1.2, colour=MASS)
    s.go(None, (3.4, y), "box")
    s.go(None, "box", (10.05, y))
    dotted_box(c, x - 1.95, y - 1.0, x + 1.95, y + 1.0)
    two(c, 3.25, y, r"$\dot m_1$ kilograms", r"$\dot m_1 h_1$ kilojoules", pos="left")
    two(c, 10.2, y, r"$\dot m_2$ kilograms", r"$\dot m_2 h_2$ kilojoules", pos="right")
    arrow(c, [(x - 0.7, 5.1), (x - 0.7, y - 0.6)], "energy")
    arrow(c, [(x + 0.7, 8.35), (x + 0.7, y + 0.6)], colour=ENERGY, width=2.0)
    words(c, x - 0.95, 5.3, "heat through the wall", pos="left", colour=ENERGY)
    words(c, x + 0.95, 8.15, "work of the shaft or the cable", pos="right", colour=ENERGY)
    panel(c, 0.15, 0.2, 7.0, 4.6)
    words(c, 0.4, 4.1, "First book, kilograms", pos="right", colour=MASS)
    words(c, 0.7, 3.45, r"$\sum \dot m_\mathrm{in} = \sum \dot m_\mathrm{out}$", pos="right")
    words(c, 0.4, 2.55, "Second book, kilojoules", pos="right", colour=ENERGY)
    words(c, 0.7, 1.9, r"$\dot Q + \dot W_\mathrm{s} = \sum \dot m h_\mathrm{out} - \sum \dot m h_\mathrm{in}$", pos="right")
    words(c, 0.4, 0.75, "through a valve: $h$ stays as it was", pos="right")
    panel(c, 7.25, 0.2, 13.3, 4.6)
    words(c, 10.27, 4.2, "$h$ in kJ/kg, from the table")
    rows = [[f"{STEAM[t][1]:.0f}", f"{STEAM[t][1] + STEAM[t][2]:.0f}"] for t in (20, 60, 100, 180)]
    Table(c, rows, head=["water", "steam"], left=[f"{t} °C" for t in (20, 60, 100, 180)], at=(9.2, 3.75), height=0.6, widths=[1.7, 1.7])
