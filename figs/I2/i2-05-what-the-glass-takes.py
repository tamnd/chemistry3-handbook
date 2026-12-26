"""I2, Chapter 5, fig:hue-sheet-glass. The empty table of the home experiment."""

from _i2_05 import page
from chb.figlib import FULL, figure
from chb.figlib.table import Table


@figure("i2-05-what-the-glass-takes", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="An empty table. The rows are the red, the green, the blue and the white square. The columns: my guess; beside the glass; through the glass, bright or dark; so the water takes. All fields are "
            "empty.")
def what_the_glass_takes(c):
    page(c, FULL, 2.3)
    head = [r"\strut " + w for w in ("square", "my guess", "beside the glass", "through the glass", "the water takes")]
    Table(c, [[r"\strut " + w, "", "", "", ""] for w in ("red", "green", "blue", "white")], head=head, height=0.95, widths=[1.9, 2.4, 2.9, 3.0, 2.9], at=(0.15, 5.6),
          align=["left", *(["center"] * 4)])
    c.text((0.15, 0.4), r"\strut Write \textbf{bright}, \textbf{less bright} or \textbf{dark}.", pos="right", gap=0, color="muted")
