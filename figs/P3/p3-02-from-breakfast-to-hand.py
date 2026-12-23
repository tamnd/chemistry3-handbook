"""P3, Chapter 2, fig:acc-chain. The way of the energy from the breakfast to the warm foot of the pump."""

from _p3 import GREY, HEAT, STOCK, STRUT, WORK, page, tint
from _p3_02 import HOT, STEEL

from chb.figlib import FULL, figure

W, H = FULL, 1.6


@figure("p3-02-from-breakfast-to-hand", size=(W, H), kind="drawing",
        alt="Four boxes in a row: the breakfast, the muscles of the arm, the air in the pump, and the metal of the pump with your hand on it. An arrow with the word work goes from the arm into the air. "
            "An arrow with the word heat goes from the air into the metal. In the air the temperature is high for a moment.")
def chain(c):
    page(c, W, H)
    boxes = ((0.2, 2.4, "breakfast", "", STOCK), (3.2, 2.4, "your arm", "", STOCK), (6.95, 2.5, "the air", "hot for a moment", HOT), (10.85, 2.4, "metal, hand", "warm", STEEL))
    for x, w, name, below, colour in boxes:
        c.rounded_rect(x, 1.45, x + w, 2.65, 0.12, color=colour, width=1.3, fill=tint(colour, 0.9))
        c.text((x + w / 2, 2.05), STRUT + name)
        if below:
            c.text((x + w / 2, 0.95), STRUT + below, color="mutedtext")
    c.arrow((2.65, 2.05), (3.15, 2.05), color=GREY, width=1.6)
    for x0, x1, word, door, colour in ((5.65, 6.9, "work", "first door", WORK), (9.5, 10.8, "heat", "second door", HEAT)):
        c.arrow((x0, 2.05), (x1, 2.05), color=colour, width=2.8)
        c.text(((x0 + x1) / 2, 2.5), STRUT + word, color=colour)
        c.text(((x0 + x1) / 2, 3.2), STRUT + door, color=colour)
