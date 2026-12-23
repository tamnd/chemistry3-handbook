"""S13, Chapter 5, fig:fla-ruler-of-colours. The ruler of the chapter: 400 to 700 nm with the names of the colours."""

from _s13 import page
from _s13_lines import Scale

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-ruler-of-colours", size=(FULL, 1.65), kind="spectrum", aspect="auto",
        alt="A band of all colours over an axis from 390 to 720 nanometres. From left to right the names violet, blue, green, yellow, orange and red stand over it.")
def ruler(c):
    page(c, FULL, 1.65)
    s = Scale(c, (0.4, 1.2, 13.1, 2.9), 390, 720)
    s.band(390, 720)
    s.axis(range(400, 701, 50), "wavelength", "nm")
    for v in range(390, 721, 10):
        c.segment((s(v), 1.2), (s(v), 1.14), color="ink", width=0.4)
    for nm, name in ((412, "violet"), (460, "blue"), (530, "green"), (578, "yellow"), (606, "orange"), (665, "red")):
        c.text((s(nm), 3.2), rf"\strut {name}", gap=0)
    for nm in (430, 495, 566, 590, 622):
        c.segment((s(nm), 2.9), (s(nm), 3.35), color="muted", width=0.5)
    c.text((0.4, 3.75), "the waves are short", pos="right", gap=0, size="footnotesize")
    c.text((13.1, 3.75), "the waves are long", pos="left", gap=0, size="footnotesize")
    c.arrow((3.6, 3.75), (9.9, 3.75), color="ink", width=0.8)
