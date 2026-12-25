"""I2, Chapter 6, fig:spn-pressed. A real powder of iron(II) before and after a stamp was pressed on it six times."""

from _i2_06 import page
from chb.figlib import FULL, figure, photo


@figure("i2-06-pressed-powder-turns-pink", size=(FULL, 2.3), aspect="auto", kind="photograph",
        alt="Two photographs of a round layer of powder on a dark disc. Left it is white. Right it has six round pink spots where a stamp was pressed on it, with the pressures from 25 to 250 megapascals written beside them.")
def pressed_powder_turns_pink(c):
    page(c, FULL, 2.3)
    photo.show(c, photo.read("photos/pressed-iron-powder"), 12.6, bar=False, credit=False)
