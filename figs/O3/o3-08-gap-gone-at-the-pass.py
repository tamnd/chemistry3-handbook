"""O3, Chapter 8, fig:kie-gap-gone. The gap between the two floors in the valley, no gap on the pass, and the two climbs."""

from _o3_08 import FULL, HEAVY, LIGHT, figure, floor, page, road, say, span
P = [(2.2, 1.3), (7.0, 5.0), (12.0, 0.9)]


@figure("o3-08-gap-gone-at-the-pass", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="A valley, a pass and a second valley. In the first valley the floor of C-H lies 4.8 kilojoules per mole above that of C-D. On the "
            "pass both have the same height. The climb of the molecule with D is longer by 4.8.")
def gap_gone(c):
    page(c, FULL, 2.75)
    road(c, P, ends=2.2)
    floor(c, 2.2, 2.75, 1.05, LIGHT)
    floor(c, 2.2, 1.95, 0.85, HEAVY)
    c.text((1.1, 2.75), "C−H", pos="left", color=LIGHT, gap=2)
    c.text((1.1, 1.95), "C−D", pos="left", color=HEAVY, gap=2)
    c.segment((2.2, 5.75), (10.2, 5.75), color="muted", width=0.7, dash="dotted")
    floor(c, 7.0, 5.78, 0.9, LIGHT)
    floor(c, 7.0, 5.72, 0.9, HEAVY)
    span(c, 2.0, 2.75, 5.75, "climb of H", LIGHT, "left")
    span(c, 2.6, 1.95, 5.75, "climb of D", HEAVY, "right")
    c.arrow((3.5, 3.3), (3.5, 2.77), color="ink", width=0.8)
    c.arrow((3.5, 1.4), (3.5, 1.93), color="ink", width=0.8)
    say(c, 3.65, 1.62, "gap 4.8 kJ/mol", pos="right")
    say(c, 7.0, 6.4, "on the pass: no gap")
    say(c, 7.0, 4.2, "C ··· H ··· base", "mutedtext")
    say(c, 12.0, 0.4, "after", "mutedtext")
    say(c, 2.2, 0.75, "before", "mutedtext")
