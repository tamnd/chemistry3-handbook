"""O2, Chapter 11, fig:dzn-body. Toluene and benzene in the liver."""

from _o2 import page
from _o2_11 import CENTRE, GREY, OUT, RED, Ring, arrow, at_angle, bond, group, heading, line, panel, say, tint

from chb.figlib import FULL, figure

H = 3.2
B = 0.5


@figure("o2-11-body-makes-it-soluble", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two lines. Above: toluene, with its CH3 group marked as the handle, becomes benzoic acid, and with glycine it becomes hippuric acid, which leaves with the urine. "
            "Below: benzene has no handle. The ring itself is attacked, and the products harm the marrow in the bones.")
def liver(c):
    page(c, FULL, H)
    panel(c, 0.05, 3.6, 13.35, 8.05, CENTRE, tint(CENTRE, 0.95), 0.9)
    panel(c, 0.05, 0.1, 13.35, 3.35, RED, tint(RED, 0.95), 0.9)
    y = 6.0
    r = Ring(c, 1.0, y, B, turn=-90)
    r.guest(1, "CH3", OUT)
    c.segment((1.85, 5.62), (2.5, 5.62), color=OUT, width=1.2)
    say(c, 2.2, 5.3, "the handle", OUT)
    heading(c, 1.35, 7.4, "toluene")
    arrow(c, (3.2, y), (4.2, y), "oxygen")
    r = Ring(c, 4.95, y, B, turn=-90)
    r.guest(1, "CO2H", CENTRE)
    heading(c, 5.5, 7.4, "benzoic acid")
    arrow(c, (7.0, y), (8.0, y), "glycine")
    r = Ring(c, 8.75, y, B, turn=-90)
    k = r.out(1)
    o = k + 0.5 * at_angle(90)
    n = k + 0.58 * at_angle(-30)
    d = n + 0.58 * at_angle(30)
    e = d + 0.58 * at_angle(-30)
    line(c, r[1], k)
    bond(c, k, o, 2, first=0)
    group(c, o, "O")
    bond(c, k, n, first=0)
    bond(c, n, d, last=0)
    group(c, n, "N")
    bond(c, n, n + 0.45 * at_angle(-90))
    group(c, n + 0.45 * at_angle(-90), "H")
    bond(c, d, e, first=0)
    group(c, e, "CO2H", colour=CENTRE)
    heading(c, 10.3, 7.4, "hippuric acid")
    say(c, 10.3, 4.25, "dissolves in water, leaves with the urine", CENTRE)
    y = 1.5
    Ring(c, 1.0, y, B)
    heading(c, 1.35, 2.85, "benzene")
    say(c, 1.75, y, "no handle", GREY, pos="right")
    arrow(c, (3.75, y), (4.75, y), colour=RED, width=1.3)
    Ring(c, 5.6, y, B, colour=RED, width=1.3)
    say(c, 6.2, y + 0.23, "the ring itself", RED, pos="right")
    say(c, 6.2, y - 0.22, "is attacked", RED, pos="right")
    arrow(c, (8.45, y), (9.35, y), colour=RED, width=1.3)
    say(c, 9.6, y + 0.23, "products that harm", pos="right")
    say(c, 9.6, y - 0.22, "the marrow in the bones", pos="right")
