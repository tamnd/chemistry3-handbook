"""O2, Chapter 11, fig:dzn-side-chain. Four side chains, a strong oxidant, and what is left."""

from _o2 import cross, page
from _o2_11 import CENTRE, GREY, OUT, Ring, arrow, at_angle, group, heading, line, panel, say, tint

from chb.figlib import FULL, figure

H = 3.6
B = 0.5


@figure("o2-11-side-chain-to-acid", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four lines with an arrow for a strong oxidant. A ring with CH3, a ring with a chain of three carbon atoms and a ring with a branched chain all lead to a ring with CO2H. The H atoms on the carbon atom beside the ring are marked: three, two and one. "
            "The fourth ring has a carbon atom with three CH3 groups and no H. Its arrow has a cross, and it stays as it is.")
def chains(c):
    page(c, FULL, H)
    heading(c, 3.0, 8.85, "the side chain")
    heading(c, 10.5, 8.85, "what is left")
    for n, count in enumerate((3, 2, 1, 0)):
        y = 7.55 - 2.15 * n
        colour = CENTRE if count else GREY
        r = Ring(c, 1.6, y, B, turn=-90)
        k = r.out(1, 1.5)
        line(c, r[1], k)
        c.circle(k, 0.07, color=None, fill="ink")
        hand = {3: (90, 0, -90), 2: (120, 60), 1: (90,), 0: ()}[count]
        for a in hand:
            h = k + 0.52 * at_angle(a)
            c.segment(k, h - 0.15 * at_angle(a), color=OUT, width=1.3)
            group(c, h, "H", colour=OUT)
        if count == 2:
            line(c, k, k + 0.62 * at_angle(-30), k + 0.62 * at_angle(-30) + 0.62 * at_angle(30))
        for a in {1: (-50, 10), 0: (90, 0, -90)}.get(count, ()):
            line(c, k, k + (0.62 if count else 0.55) * at_angle(a))
            if count == 0:
                group(c, k + 0.72 * at_angle(a), "CH3", colour="ink")
        say(c, 4.85, y + 0.0, ("3 H", "2 H", "1 H", "no H")[n], OUT if count else GREY)
        arrow(c, (5.9, y), (8.1, y), "strong oxidant" if n == 0 else "", colour=colour, width=1.3, dash="solid" if count else "dashed")
        if count == 0:
            cross(c, 7.0, y)
        q = Ring(c, 9.0, y, B, turn=-90)
        if count:
            q.guest(1, "CO2H", CENTRE)
        else:
            z = q.out(1, 1.5)
            line(c, q[1], z)
            for a in (90, 0, -90):
                line(c, z, z + 0.55 * at_angle(a))
                group(c, z + 0.72 * at_angle(a), "CH3", colour="ink")
            say(c, 12.55, y, "no change", GREY)
    panel(c, 11.9, 2.4, 13.2, 8.3, CENTRE, tint(CENTRE, 0.93), 0.9)
    say(c, 12.55, 5.6, "always")
    say(c, 12.55, 5.15, "the same")
