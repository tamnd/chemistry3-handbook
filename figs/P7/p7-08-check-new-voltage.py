"""P7, Chapter 8, fig:wal-check-new-voltage. Four changes of the cell, for question 1. The new voltages are not shown."""

from _p7 import page
from _p7_08 import CELL_IN, CELL_OUT, K, NA, goldman, grid

from chb.figlib import FULL, figure

CASES = [(0.01, CELL_OUT, CELL_IN), (0.01, CELL_OUT, {**CELL_IN, "K": 50.0}), (0.01, {**CELL_OUT, "K": 8.0}, CELL_IN), (0.02, CELL_OUT, CELL_IN),
         (0.01, {**CELL_OUT, "Na": 72.5}, CELL_IN)]
assert [round(goldman((1, p, 0), o, i), 1) for p, o, i in CASES] == [-77.8, -59.3, -63.1, -71.5, -81.6]


@figure("p7-08-check-new-voltage", size=(FULL, 2.4), kind="drawing",
        alt="A table. The start: 100 potassium inside, 4 outside, 145 sodium outside, ease of sodium 0.01, voltage minus 77.8. Row A: potassium inside 50. Row B: "
            "potassium outside 8. Row C: ease of sodium 0.02. Row D: sodium outside 72.5. In the four rows the place for the voltage holds a question mark.")
def new(c):
    page(c, FULL, 2.4)
    rows = [["", K + " inside", K + " outside", NA + " outside", "ease of " + NA, "voltage"]]
    for name, (p, o, i) in zip(("start", "A", "B", "C", "D"), CASES, strict=True):
        cells = [f"{i['K']:g}", f"{o['K']:g}", f"{o['Na']:g}", f"{p:g}"]
        if name != "start":
            cells = [r"\textbf{" + w + "}" if w != v else w for w, v in zip(cells, rows[1][1:5], strict=True)]
        rows.append([name, *cells, r"$-77.8$ mV" if name == "start" else "?"])
    grid(c, 0.3, 5.75, (1.4, 2.2, 2.35, 2.45, 2.25, 2.2), rows, h=0.78)
    c.text((0.42, 0.6), r"\strut concentrations in mmol/L, 12 mmol/L of sodium inside, ease of potassium = 1, 37 °C", pos="right", gap=0, color="mutedtext")
