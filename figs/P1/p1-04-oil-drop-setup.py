"""P1, Chapter 4, fig:nuc-oil-drop-setup. The box of Millikan, drawn after the words and Fig. 3 of millikan1917, page 65."""

from _p1_04 import METAL, NEG, glass, plate

from chb.figlib import BACK, WIDE, figure, tint

OIL = "#B7791F"
DROPS = ((1.45, 3.55), (1.9, 3.75), (2.3, 3.45), (2.75, 3.65), (3.25, 3.5), (3.6, 3.78), (2.05, 3.2), (2.95, 3.15),
         (2.5, 2.95), (3.4, 3.1), (1.6, 3.05))


@figure("p1-04-oil-drop-setup", size=(WIDE, 2.5), kind="apparatus",
        alt="A box seen in section. An atomizer blows small drops of oil into the upper chamber. One drop has fallen through "
            "a small hole in the upper of two metal plates and hangs between the plates, which are 16 millimetres apart. "
            "A lamp lights the drop from the left, and a telescope looks at it from the right. A battery of several "
            "thousand volts and a switch are connected to the two plates.")
def oil_drop_setup(c):
    # the chamber of the spray
    glass(c, [(0.9, 2.35), (0.9, 4.1), (4.1, 4.1), (4.1, 2.35)])
    for p in DROPS:
        c.circle(p, 0.035, color=None, fill=OIL)
    # the atomizer
    c.polygon([(0.95, 3.62), (0.35, 3.72), (0.35, 3.52)], fill=tint(METAL, 0.5), width=0.6)
    c.circle((0.05, 3.62), 0.3, color="ink", width=0.7, fill=tint(METAL, 0.75))
    # the plates with the hole
    plate(c, 0.5, 2.38, 2.15, 0.18, 1)
    plate(c, 2.62, 4.5, 2.15, 0.18, 1)
    plate(c, 0.5, 4.5, 0.6, 0.18, -1)
    # light, drop, telescope
    c.polygon([(0.05, 1.62), (2.5, 1.47), (2.5, 1.45), (0.05, 1.3)], fill="#FBE7A1", color=None, layer=BACK)
    c.circle((-0.05, 1.46), 0.16, color="ink", width=0.7, fill="#FBE7A1")
    c.circle((2.5, 1.46), 0.07, color=None, fill=OIL)
    c.segment((2.62, 1.46), (4.75, 1.46), color="muted", width=0.6, dash="dashed")
    c.rounded_rect(4.75, 1.28, 5.65, 1.64, 0.04, color="ink", width=0.7, fill=tint(METAL, 0.5))
    c.rounded_rect(5.65, 1.34, 5.95, 1.58, 0.03, color="ink", width=0.7, fill=tint(METAL, 0.3))
    # the battery
    x = 6.75
    c.path([(4.5, 2.24), (x, 2.24), (x, 1.62)], color="ink", width=0.8)
    c.path([(4.5, 0.69), (x, 0.69), (x, 1.3)], color="ink", width=0.8)
    for y, h in ((1.62, 0.26), (1.51, 0.14), (1.41, 0.26), (1.3, 0.14)):
        c.segment((x - h, y), (x + h, y), color="ink", width=1.3)
    # the distance of the plates
    c.segment((1.1, 0.8), (1.1, 1.2), color="muted", width=0.6)
    c.segment((1.1, 1.75), (1.1, 2.13), color="muted", width=0.6)
    c.text((1.1, 1.0), "16 mm", pos="left", gap=3, size="footnotesize")
    # names
    c.text((4.2, 3.6), "spray of oil", pos="right", gap=2)
    c.text((0.05, 3.95), "atomizer", pos="above", gap=0)
    c.text((-0.05, 1.65), "light", pos="above", gap=0)
    c.text((2.5, 1.36), "one drop", pos="below", gap=2, color=NEG)
    c.text((5.3, 1.26), "telescope", pos="below", gap=2)
    c.text((x + 0.3, 1.46), "battery", pos="right", gap=2)
