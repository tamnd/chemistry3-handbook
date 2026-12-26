"""I2, Chapter 5, fig:hue-one-electron. The one electron of titanium(III) goes from the lower shelf to the upper one."""

from _i2_05 import light, page, shelves
from chb.figlib import FULL, boxes, figure

COLOURS = "real"


@figure("i2-05-titanium-one-electron", size=(FULL, 2.0), aspect="auto", kind="energy-profile",
        alt="Two pictures of the shelves of titanium(III). Left: one electron on the lower shelf of three, the upper shelf of two is empty, and an arrow of blue-green light comes. "
            "Right: the electron stands on the upper shelf and the light is gone. The gap is 20,300 per centimetre.")
def titanium_one_electron(c):
    page(c, FULL, 2.0)
    shelves(c, 3.4, 1.3, 2.4, 1, label="", names=True)
    shelves(c, 9.3, 1.3, 2.4, 0, label=r"20,300 cm$^{-1}$", names=False)
    boxes.spin(c, 9.3 - 0.38, 1.3 + 2.4 + 0.25, "u", height=0.62)
    c.arrow((0.1, 2.5), (1.9, 2.5), color=light(493), width=3.0)
    c.text((1.0, 2.95), r"\strut 493 nm", gap=0)
    c.arrow((5.5, 2.5), (7.1, 2.5), color="muted", width=1.2)
    c.text((3.4, 0.45), r"\strut before: light comes", gap=0, color="muted")
    c.text((9.3, 0.45), r"\strut after: the light is gone", gap=0, color="muted")
