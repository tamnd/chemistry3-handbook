"""I2, Chapter 5, fig:hue-filter. A white lamp, a glass of the colour green, and an eye, with an empty spectrum."""

from _i2_05 import Strip, page
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-problem-filter-of-a-lamp", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Left: a white lamp, a flat piece of green glass before it, and a green ray that comes out. Right: empty axes from 400 to 700 nm above a rainbow, for a drawing of the bands of the glass.")
def problem_filter_of_a_lamp(c):
    page(c, FULL, 2.0)
    c.circle((1.3, 2.9), 0.65, fill="white", width=1.4)
    for dy in (-0.25, 0.0, 0.25):
        c.arrow((2.1, 2.9 + dy), (3.6, 2.9 + dy), color="muted", width=1.6)
        c.arrow((4.35, 2.9 + dy), (5.8, 2.9 + dy), color="#15803D", width=2.2)
    c.rounded_rect(3.7, 1.5, 4.2, 4.3, 0.06, color="#166534", fill="#4ADE80", width=1.2)
    c.text((1.3, 0.8), r"\strut white lamp", gap=0, color="muted")
    c.text((3.95, 0.8), r"\strut signal glass", gap=0, color="muted")
    s = Strip(c, 7.3, 12.6)
    s.frame(1.6, 4.4, names=False)
    s.rainbow(1.05, 1.5)
    s.ticks(1.0)
    c.text((7.5, 4.6), r"\strut light taken away?", pos="right", gap=0, color="muted")
