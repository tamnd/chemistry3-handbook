"""P4, Chapter 13, fig:jum-stopped-flow-parts. The parts of a stopped flow and its record."""

from _p4_13 import FORMED, FULL, HIDDEN, LIGHT, UNDER, USED, beam, bulb, detector, frame, lines, math, page, syringe, tint, way

from chb.figlib import figure


@figure("p4-13-stopped-flow-parts", size=(FULL, 3.0), kind="apparatus",
        alt="Two syringes lie at the left, one with A and one with B, and a block presses both. Their liquids meet in a mixer and go through a cell into a third syringe. Its "
            "piston stands at a wall, the stop. A lamp sends light through the cell to a detector. A small record goes down like an exponential.")
def parts(c):
    page(c, FULL, 3.0)
    y = 5.0
    for s, colour, words in ((1, USED, "A"), (-1, FORMED, "B")):
        e = syringe(c, 4.6, y + 0.75 * s, 2.2, 0.36, 1, colour, 0.3)
        c.text((3.4, y + 0.75 * s), words, pos="center", color=colour)
        c.path([(4.6, y + 0.75 * s), (5.05, y + 0.75 * s), (5.45, y + 0.12 * s)], width=1.1)
    c.polygon([(e - 0.35, y - 1.2), (e, y - 1.2), (e, y + 1.2), (e - 0.35, y + 1.2)], fill=tint("ink", 0.8), width=1.0)
    way(c, (0.25, y), (e - 0.4, y), width=2.2)
    c.circle((5.75, y), 0.36, n=50, width=1.2, fill=tint(HIDDEN, 0.45))
    c.text((5.75, y + 0.72), "mixer", pos="center")
    c.polygon([(6.1, y - 0.13), (9.6, y - 0.13), (9.6, y + 0.13), (6.1, y + 0.13)], fill=tint(HIDDEN, 0.6), color=None, layer=UNDER)
    for s in (-1, 1):
        for a, b in ((6.1, 7.2), (8.0, 9.6)):
            c.segment((a, y + 0.13 * s), (b, y + 0.13 * s), width=1.1)
    c.polygon([(7.2, y - 0.42), (8.0, y - 0.42), (8.0, y + 0.42), (7.2, y + 0.42)], fill=tint(HIDDEN, 0.6), width=1.2)
    c.text((8.15, y + 0.72), "cell", pos="right", gap=0)
    # the third syringe, piston at the stop
    c.polygon([(9.6, y - 0.36), (11.5, y - 0.36), (11.5, y + 0.36), (9.6, y + 0.36)], fill=tint(HIDDEN, 0.7), color=None, layer=UNDER)
    c.path([(12.0, y + 0.36), (9.6, y + 0.36), (9.6, y + 0.13)], width=1.1)
    c.path([(12.0, y - 0.36), (9.6, y - 0.36), (9.6, y - 0.13)], width=1.1)
    c.segment((11.5, y - 0.36), (11.5, y + 0.36), width=2.2)
    c.segment((11.5, y), (12.45, y), width=1.6)
    c.polygon([(12.45, y - 0.9), (12.85, y - 0.9), (12.85, y + 0.9), (12.45, y + 0.9)], fill=tint("ink", 0.5), width=1.0)
    c.text((12.6, y + 1.2), "stop", pos="center")
    bulb(c, 7.6, y + 1.85, 0.25)
    beam(c, (7.6, y + 1.4), (7.6, y + 0.5))
    beam(c, (7.6, y - 0.5), (7.6, y - 1.1), arrow=False)
    c.text((7.15, y + 1.85), "light", pos="left", gap=0, color=LIGHT)
    c.rounded_rect(7.15, y - 1.65, 8.05, y - 1.1, 0.08, color="ink", fill=tint("ink", 0.75), width=1.0)
    c.text((7.0, y - 1.38), "detector", pos="left", gap=0)
    way(c, (8.05, y - 1.38), (8.75, y - 1.75), width=0.9)
    f = frame(c, (0, 5), (0, 1), (9.2, 0.75, 12.4, 2.85))
    f.axes("t", "\\mathrm{signal}", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(lambda t: 0.08 + 0.85 * math.exp(-t), 0, 5, color=HIDDEN, width=2.0)
    lines(c, 0.2, 2.4, "1. Both syringes are pressed.", "2. The stream fills the third syringe.", "3. Its piston hits the stop.", "4. The mixture stands still,",
          "    and the record begins.", pos="right", step=0.47)
