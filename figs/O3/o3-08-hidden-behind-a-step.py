"""O3, Chapter 8, fig:kie-hidden. Two passes in a row, the first one high and the second one low."""

from _o3_08 import FULL, HEAVY, LIGHT, both, figure, floor, page, road, say
P = [(1.6, 1.3), (4.6, 5.2), (7.2, 2.3), (9.6, 4.0), (12.2, 0.9)]


@figure("o3-08-hidden-behind-a-step", size=(FULL, 2.75), aspect="auto", kind="energy-profile",
        alt="A way with two passes. The first pass is high, and the gap between the floors of H and D is the same there as at the start. The second "
            "pass is lower, and the gap is gone there. H and D climb equally far to the highest pass.")
def hidden(c):
    page(c, FULL, 2.75)
    road(c, P, ends=2.0)
    for x, y, gap, half in ((1.6, 1.85, 0.5, 0.75), (4.6, 5.65, 0.5, 0.6), (7.2, 2.85, 0.5, 0.6), (9.6, 4.5, 0.07, 0.6)):
        named, side = x < 5, -1 if x < 2 else 1
        floor(c, x, y + gap, half, LIGHT, "H" if named else "", side, gap=2)
        floor(c, x, y, half, HEAVY, "D" if named else "", side, gap=2)
    c.text((10.25, 4.53), "H, D", pos="right", gap=2)
    for x, y, ink in ((1.35, 2.35, LIGHT), (1.85, 1.85, HEAVY)):
        c.arrow((x, y), (x, y + 3.8), color=ink, width=0.9, both=True)
    say(c, 0.1, 6.75, "equal climbs", pos="right")
    say(c, 5.65, 6.4, "slow step: H is not touched", pos="right")
    say(c, 10.0, 5.1, "C−H breaks here", pos="center")
