"""S13, Chapter 1, fig:ray-tube-parts. The tube with its two metal plates, the ray and the green end."""

from _s13_01 import ELECTRON, GLOW, WIDE, anode, cathode, figure, page, tube


@figure("s13-01-tube-parts", size=(WIDE, 1.8), kind="apparatus",
        alt="A glass tube. At the left is the minus plate, then the plus plate with a hole in it. A blue line starts at the minus "
            "plate, goes through the hole and ends at the round end at the right, which glows green. The pump sits at a short pipe "
            "below the tube.")
def parts(c):
    page(c, WIDE, 1.8)
    y = 2.35
    c.segment((4.4, y - 0.5), (4.4, 1.0), color="muted", width=1.0)
    c.segment((4.7, y - 0.5), (4.7, 1.0), color="muted", width=1.0)
    end = tube(c, 1.3, y, long=8.7, neck=0.5, belly=1.2)
    cathode(c, 1.95, y)
    anode(c, 3.5, y, h=0.8, neck=0.5)
    c.segment((2.08, y), (end - 0.1, y), color=ELECTRON, width=1.5)
    c.circle((end - 0.1, y), 0.11, color=GLOW, fill=GLOW, width=0.4)
    c.text((2.0, y - 0.62), "minus plate", pos="below", gap=2)
    c.text((3.85, y + 1.0), "plus plate with a hole", pos="right", gap=2)
    c.text((end - 1.3, y + 0.05), "ray", pos="above", gap=3, color=ELECTRON)
    c.text((end - 0.6, y - 1.25), "glass that glows", pos="below", gap=2, color=GLOW)
    c.text((4.55, 1.0), "to the pump", pos="below", gap=2)
