"""F3, Chapter 11, fig:man-lab-way-three. The small bottle on the scale three times: empty, full of tap water and full of salt water."""

from _f3_11 import IN, KNOWN
from _f3_11_lab import TAP, WATER, label, scale, small_bottle

from chb.figlib import FULL, figure

STATES = [("empty and dry", "white", r"m_0"), ("full of tap water", TAP, r"m_1"), ("full of salt water", WATER, r"m_2")]


@figure("f3-11-lab-way-three", size=(FULL, 3.05), kind="apparatus",
        alt="The same small bottle on a kitchen scale three times: empty, full to the brim with tap water, and full to the brim with salt water. It has the label salt "
            "water, do not drink. Above stands: everybody wears safety glasses. Below stands the density: the mass of the salt water, m2 minus m0, divided by the mass of the tap water, m1 minus m0, times 0.998 grams per millilitre.")
def way_three(c):
    for k, (words, fill, mass) in enumerate(STATES):
        x = 2.1 + 4.4 * k
        top = scale(c, x, 0, "")
        c.label((x, 0.3), mass, pos="center", size="footnotesize")
        small_bottle(c, x, top, fill)
        label(c, x, top + 1.05, w=2.3)
        c.text((x, 4.0), words, pos="center", color=(("ink", KNOWN, IN)[k]))
        if k:
            c.arrow((x - 2.75, 1.8), (x - 1.6, 1.8), color="muted", width=1.0)
    c.text((6.5, 4.65), "everybody wears safety glasses", pos="center", color="muted")
    c.label((6.5, -1.15), r"\text{density} = \frac{m_2 - m_0}{m_1 - m_0} \times 0.998\ \mathrm{g/mL}", pos="center")
    c.view(0, 13.2, -1.75, 4.95)
