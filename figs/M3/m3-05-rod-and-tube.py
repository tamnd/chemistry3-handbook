"""M3, Chapter 5, fig:idx-rod-and-tube. The sections of a full rod and of a tube of the aluminium alloy that are equally stiff, 40 times larger. Computed from map-of-solids."""

from _propmap import BACK, FULL, METAL, RIGHT, WRONG, figure, note, page, rod, say, tint

SCALE = 0.32                                            # centimetres of the page for one millimetre


@figure("m3-05-rod-and-tube", size=(FULL, 2.7), kind="drawing",
        alt="Left, a full round section 9.4 millimetres wide. Right, a ring 12.3 millimetres wide with a wall of 0.6 millimetres. Below them two bars for the mass of half a metre, 94 grams and 30 grams. Both are equally stiff.")
def both(c):
    page(c, FULL, 2.7)
    d, m, _ = rod("Al")
    e, n, _ = rod("Al", wall=0.1)
    for x, wide, mass, name in ((3.6, d, m, "full rod"), (9.9, e, n, "tube")):
        r = SCALE * wide / 2
        c.circle((x, 4.0), r, color=METAL, width=1.0, fill=tint(METAL, 0.5))
        if name == "tube":
            c.circle((x, 4.0), 0.9 * r, color=METAL, width=1.0, fill="white")
        c.path([(x - r, 1.75), (x + r, 1.75)], color="ink", width=0.9, arrow="<->")
        say(c, x, 6.4, name)
        say(c, x, 1.4, f"{wide:.1f} mm")
        c.polygon([(x - 2.4, 0.4), (x - 2.4 + mass * 0.04, 0.4), (x - 2.4 + mass * 0.04, 0.8), (x - 2.4, 0.8)], color=RIGHT if name == "tube" else WRONG, width=0.9, fill=tint(RIGHT if name == "tube" else WRONG, 0.6), layer=BACK)
        say(c, x - 2.3 + mass * 0.04, 0.6, f"{mass:.0f} g", pos="right")
    say(c, 6.65, 4.2, "equally", "stiff", color="mutedtext")
    note(c, 13.35, 0.2, "computed")
