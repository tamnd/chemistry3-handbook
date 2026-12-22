"""P2, Chapter 3, fig:hea-system-borders. The cold pack in a room, with three choices of the system."""

from _p2_03 import HEAT_IN, HEAT_OUT, Q_COLD, SYSTEM, bag

from chb.figlib import BACK, FULL, figure, tint


def scene(c, room, pack, words):
    c.view(0, 10, 0, 8.4)
    c.path([(0.3, 1.5), (9.7, 1.5), (9.7, 8.1), (0.3, 8.1)], closed=True, color="muted", width=0.7,
           fill=tint(SYSTEM, 0.82) if room else None, layer=BACK)
    bag(c, 3.0, 3.6, 4.0, 2.2, fill=tint(SYSTEM, 0.6) if pack else "white")
    c.text((5, 4.7), "pack")
    c.text((5, 7.35), "hand and room")
    c.label((5, 0.6), words, pos="center")


def border(c, x0, y0, x1, y1, r=0.4):
    c.rounded_rect(x0, y0, x1, y1, r, color=SYSTEM, width=1.6, dash="dashed")


@figure("p2-03-system-borders", size=(FULL, 1.9), panels=3, kind="drawing",
        alt="Three pictures of one cold pack in a room. In the first the pack is the system, heat goes in across its "
            "border, and q is plus 3.2 kilojoules. In the second the hand and the room are the system, heat goes out, and "
            "q is minus 3.2 kilojoules. In the third everything is the system, no heat crosses the border, and q is zero.")
def system_borders(a, b, c):
    q = f"{Q_COLD:.1f}"
    for p, room, pack, words, name in ((a, False, True, rf"q = +{q}\ \mathrm{{kJ}}", "system: the pack"),
                                       (b, True, False, rf"q = -{q}\ \mathrm{{kJ}}", "system: hand and room"),
                                       (c, True, True, r"q = 0", "system: all of it")):
        scene(p, room, pack, words)
        p.caption = name
    border(a, 2.6, 3.2, 7.4, 6.2)
    border(b, 2.6, 3.2, 7.4, 6.2)
    border(c, 0.05, 1.25, 9.95, 8.35)
    for x0, x1 in ((0.9, 2.95), (9.1, 7.05)):
        a.arrow((x0, 4.7), (x1, 4.7), color=HEAT_IN, width=1.8)
        b.arrow((x0, 4.7), (x1, 4.7), color=HEAT_OUT, width=1.8)
        c.arrow((x0, 4.7), (x1, 4.7), color="muted", width=1.8)
