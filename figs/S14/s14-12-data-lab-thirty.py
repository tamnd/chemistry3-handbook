"""S14, Chapter 12, fig:des-data-lab-thirty. Empty rows for the ten letters of the data lab."""

from _s14_12 import COLOUR, KINDS, NAME, badge, page, tint

from chb.figlib import FULL, figure
from chb.figlib.physics import Frame


@figure("s14-12-data-lab-thirty", size=(FULL, 2.35), kind="graph",
        alt="An empty graph with a temperature axis from minus 300 to 4000 degrees Celsius and five rows: small molecules, ions, metal, giant covalent, and not sure. A dashed line stands at "
            "300 degrees.")
def empty(c):
    page(c, FULL, 2.35)
    f = Frame(c, (-300, 4000), (-0.6, 4.5), box=(3.75, 0.75, 12.2, 5.4))
    f.axes(r"t", "", "°C", xticks=[0, 1000, 2000, 3000, 4000], xticklabels=["0", "1{,}000", "2{,}000", "3{,}000", "4{,}000"], yticks=[], over=(0.3, 0))
    for k, kind in enumerate((*KINDS, "between")):
        y = f(0, 4 - k)[1]
        colour = COLOUR[kind]
        c.rounded_rect(f(-300, 0)[0], y - 0.32, f(4000, 0)[0], y + 0.32, 0.04, color=tint(colour, 0.6), width=0.6, fill=tint(colour, 0.95))
        if kind in KINDS:
            badge(c, 0.45, y, kind)
        else:
            c.text((0.45, y), "?", pos="center", color=colour)
        c.text((0.85, y), r"\strut " + NAME.get(kind, "not sure"), pos="right", gap=1)
    c.path([f(300, -0.6), f(300, 4.5)], color="ink", width=0.9, dash="dashed")
