"""F2, Chapter 11, fig:air-bubbler. A bubbler with gas that flows, and one with no flow. An idea in section."""

from _f2_11 import NITROGEN, OXYGEN
from _f2_11_line import FILL, bubbler, end, pipe

from chb.figlib import WIDE, figure


@figure("f2-11-bubbler", size=(WIDE, 2.15), kind="drawing",
        alt="Two small vessels with oil. (a) A tube from the line above ends under the oil. Bubbles come out of it, rise, and an arrow shows gas that leaves through the side arm to the room. "
            "(b) No bubbles. The oil has risen a little in the tube, and an arrow of air from the room ends at the surface of the oil.")
def door(c):
    c.view(0, 10.7, 0, 5.41)
    for x0, letter, flow in ((0.0, "a", True), (5.5, "b", False)):
        x, y, s = x0 + 2.0, 0.45, 2.0
        pipe(c, [(x0 + 0.5, 4.85), (x0 + 3.9, 4.85)], fill=FILL["gas"])
        bubbler(c, x, y, s=s, flow=flow, back=not flow)
        pipe(c, [(x, 4.76), (x, 4.0)], fill=FILL["gas"], w=9.0)
        pipe(c, [(x0 + 0.5, 4.85), (x0 + 3.9, 4.85)], fill=FILL["gas"])
        end(c, (x0 + 3.9, 4.85))
        c.text((x0 + 0.1, 2.9), f"({letter})", pos="right", gap=0, color="mutedtext")
        c.text((x0 + 0.62, 0.95), "oil", gap=0, color="ink")
        c.segment((x0 + 0.85, 0.95), (x - 0.7, 1.0), color="muted", width=0.7)
        if flow:
            c.segment((x, 4.0), (x, 2.2), color=NITROGEN, width=1.6, arrow="->")
            c.path([(x + 0.45, 1.95), (x + 0.5, 2.5), (x + 0.95, 2.62), (x + 2.35, 2.62)], smooth=True, color=NITROGEN, width=1.6, arrow="->")
            c.text((x + 2.45, 2.62), "out", pos="right", gap=0, color=NITROGEN)
        else:
            c.path([(x + 2.35, 2.62), (x + 0.95, 2.62), (x + 0.5, 2.5), (x + 0.45, 1.8)], smooth=True, color=OXYGEN, width=1.6, arrow="->")
            c.text((x + 2.45, 2.62), "air", pos="right", gap=0, color=OXYGEN)

