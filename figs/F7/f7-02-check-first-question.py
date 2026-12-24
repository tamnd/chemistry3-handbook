"""F7, Chapter 2, fig:knd-first-question. Six molecules for the check: which of them leave the path at question 1 or 2?"""

from _f7 import page
from _f7_02 import ce, read, show

from chb.figlib import FULL, figure


@figure("f7-02-check-first-question", size=(FULL, 1.6), kind="molecule-3d",
        alt="Six molecules in a row, without axes: carbon dioxide, sulfur hexafluoride, trichloromethane, hydrogen cyanide, tetrachloromethane and xenon tetrafluoride.")
def six(c):
    page(c, FULL, 1.6)
    row = [("carbon-dioxide", "CO2", (1, 0, 0), (0, 90), 0.62, 60), ("sulfur-hexafluoride", "SF6", (0, 1, 0), (24, 18), 0.56, 0), ("trichloromethane", "CHCl3", None, (30, 16), 0.5, 0),
           ("hydrogen-cyanide", "HCN", (1, 0, 0), (0, 90), 0.62, 60), ("tetrachloromethane", "CCl4", (0, 1, 0), (24, 18), 0.5, 0), ("xenon-tetrafluoride", "XeF4", (0, 1, 0), (25, 25), 0.5, 0)]
    for k, (file, formula, way, view, scale, lean) in enumerate(row):
        x = 1.12 + 2.24 * k
        model = read(file, way or (0, 1, 0))
        if lean:                                                             # a line that leans, so that it reads as a line in space
            view = (55, 20)
            model = (model[0], model[1][:, [1, 0, 2]])
        show(c, model, (*view, scale, (x, 2.35)))
        c.label((x, 0.45), ce(formula), pos="center")
