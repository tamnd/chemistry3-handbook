"""P5, Chapter 7, fig:ram-machine. The parts of a Raman machine under a closed cover, seen from the side."""

from _p5 import GLASS, GREY, SHAKE, STRUT, page, photon, tint

from chb.figlib import figure


@figure("p5-07-machine-with-a-filter", size=(5.3, 2.85), kind="drawing",
        alt="A machine in a closed cover, seen from the side. On the left a laser sends its beam to the right through the sample into a block that stops it. From the sample light goes up through a lens to a filter. Over the filter only the changed light is left. It goes on to a grating, which sends it as a fan of colours to a camera on the right.")
def machine(c):
    page(c, 5.3, 2.85)
    c.rounded_rect(0.4, 0.55, 13.0, 6.9, 0.2, color="ink", width=2.4, fill="#F4F5F7")
    c.text((0.75, 6.5), STRUT + "closed cover", pos="right", size="small", color="mutedtext", gap=0)
    c.rounded_rect(0.8, 1.35, 3.0, 2.25, 0.08, color=GREY, width=1.1, fill="#D5D9DE")
    c.text((1.9, 1.8), STRUT + "laser")
    c.segment((3.0, 1.8), (9.9, 1.8), width=2.4)
    c.rounded_rect(4.9, 1.25, 5.9, 2.35, 0.08, color=GLASS, width=1.3, fill=tint(GLASS, 0.9))
    c.segment((4.9, 1.8), (5.9, 1.8), width=2.4)
    c.text((5.4, 1.2), STRUT + "sample", pos="below", size="small", gap=0)
    c.rounded_rect(9.9, 1.3, 10.5, 2.3, 0.05, color="ink", width=1.0, fill="#3B4048")
    c.text((10.65, 1.8), STRUT + "end of the beam", pos="right", size="small", gap=0)
    for dx in (-0.55, 0.55):
        c.path([(5.4, 1.9), (5.4 + dx, 2.95), (5.4 + dx, 4.0)], width=0.8)
    for dx in (-0.25, 0.25):
        c.path([(5.4, 1.9), (5.4 + dx, 2.95), (5.4 + dx, 4.0)], color=SHAKE, width=1.0, dash="dashed")
    c.path([(5.4 + 0.75 * k / 20, 2.95 + 0.13 * (1 - (k / 20) ** 2)) for k in range(-20, 21)] + [(5.4 + 0.75 * k / 20, 2.95 - 0.13 * (1 - (k / 20) ** 2)) for k in range(20, -21, -1)],
           closed=True, color=GLASS, width=1.0, fill=tint(GLASS, 0.75))
    c.text((4.5, 2.95), STRUT + "lens", pos="left", size="small", gap=0)
    c.polygon([(4.6, 4.0), (6.2, 4.0), (6.2, 4.2), (4.6, 4.2)], color=GREY, width=0.9, fill="#8A9099")
    c.text((4.5, 4.15), STRUT + "filter", pos="left", size="small", gap=0)
    c.text((6.35, 4.1), STRUT + "stops the colour of the lamp", pos="right", size="small", color="mutedtext", gap=0)
    for dx in (-0.25, 0.25):
        c.segment((5.4 + dx, 4.2), (5.4 + dx, 5.42 + dx), color=SHAKE, width=1.0, dash="dashed")
    c.segment((4.85, 4.95), (6.0, 6.1), color=GREY, width=3.0)
    c.text((4.7, 5.6), STRUT + "grating", pos="left", size="small", gap=0)
    for k, y in enumerate((4.85, 5.3, 5.75)):
        c.arrow((5.5 + 0.02 * k, 5.45), (9.85, y), color=SHAKE, width=1.0, dash="dashed")
    c.rounded_rect(9.9, 4.5, 11.0, 6.1, 0.08, color=GREY, width=1.1, fill="#D5D9DE")
    c.text((11.15, 5.3), STRUT + "camera", pos="right", gap=0)
    c.text((7.9, 5.98), STRUT + "one place for each colour", size="small", color="mutedtext")
