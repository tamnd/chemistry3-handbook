"""I2, Chapter 9, fig:hsb-sheet. Ten ions without their names."""

from _i2_09_sheet import sheet

from chb.figlib import FULL, figure


@figure("i2-09-sheet-two-orders", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Ten small graphs with the letters A to H, J and K. In each the logarithm of the first constant of fluoride, chloride, bromide and iodide. C falls steeply, D rises "
            "steeply, F and H rise, B is flat, and the others fall a little. The table below has the numbers.")
def ten(c):
    sheet(c, FULL, 3.0, False)
