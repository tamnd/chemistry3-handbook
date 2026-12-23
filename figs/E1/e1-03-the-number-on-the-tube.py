"""E1, Chapter 3, fig:tee-tube. The back of an invented tube with its small print, and the number made large."""

from _e1 import page, tint
from _e1_03 import STRUT
from _e1_label import pack

from chb.figlib import FILL, FULL, figure


@figure("e1-03-the-number-on-the-tube", size=(FULL, 2.2), kind="drawing",
        alt="The back of a tube of toothpaste. Its list begins with Aqua, Hydrated Silica and Sorbitol and has Sodium Fluoride in it. The line 1450 ppm F has a "
            "coloured ground, and a circle beside the tube shows it large.")
def tube(c):
    page(c, FULL, 2.2)
    lines = ("Aqua, Hydrated Silica, Sorbitol,", "Glycerin, Sodium Lauryl Sulfate,", "Cellulose Gum, Aroma, Sodium", "Fluoride, Sodium Saccharin, CI 77891", "Contains: Sodium Fluoride",
             "(1450 ppm F)")
    ends = pack(c, 0.4, 0.55, 6.5, 4.6, "TOOTHPASTE", lines, "#0F6868", kind="tube", marks=(5,))
    p = ends[5][1]
    m, r = (10.6, 3.0), 1.75
    c.path([(p[0], p[1] + 0.2), (m[0] - 0.75, m[1] + 1.58)], color="muted", width=0.7)
    c.path([(p[0], p[1] - 0.2), (m[0] - 0.75, m[1] - 1.58)], color="muted", width=0.7)
    c.circle(m, r, color="#0F6868", width=2.2, fill=tint("#0F6868", 0.92), layer=FILL)
    c.text((m[0], m[1] + 0.3), STRUT + "1450 ppm F", size="Large")
    c.text((m[0], m[1] - 0.55), STRUT + "What is counted here,")
    c.text((m[0], m[1] - 0.95), STRUT + "and what is it for?")
