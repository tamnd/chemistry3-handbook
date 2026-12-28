"""T4, Chapter 5: the net in three views"""

import math

from _t4_05 import arrow, chem, ENERGY, figure, FULL, GONE, MASS, page, panel, PLATINUM, pt, tint, words

H = 2.85


@figure("t4-05-three-views-a-gauze", size=(FULL, H), kind="three-views",
        alt="Three views of the burning of ammonia. What you see: a round red-hot net, ammonia and air come from above, hot gas leaves below. What the molecules do: ammonia and oxygen touch a wire, and nitrogen monoxide and water leave it. What the symbols say: four ammonia and five oxygen give four nitrogen monoxide and six water, and 905.5 kilojoules are set free.")
def f(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.4, 7.1)
    panel(c, 4.55, 0.1, 8.95, 7.1)
    panel(c, 9.1, 0.1, 13.35, 7.1)
    words(c, 2.25, 6.75, "What you see")
    words(c, 6.75, 6.75, "What the molecules do")
    words(c, 11.22, 6.75, "What the symbols say")
    c.path([(2.25 + 1.75 * math.cos(2 * math.pi * k / 72), 3.5 + 0.75 * math.sin(2 * math.pi * k / 72)) for k in range(72)], closed=True, color=ENERGY, width=1.6, fill=tint(ENERGY, 0.62))
    for k in range(-6, 7):
        t = k / 7
        s = math.sqrt(1 - t * t)
        c.segment((2.25 + 1.75 * t, 3.5 - 0.75 * s), (2.25 + 1.75 * t, 3.5 + 0.75 * s), color=ENERGY, width=0.6)
        c.segment((2.25 - 1.75 * s, 3.5 + 0.75 * t), (2.25 + 1.75 * s, 3.5 + 0.75 * t), color=ENERGY, width=0.6)
    for x in (1.3, 2.25, 3.2):
        arrow(c, [(x, 5.75), (x, 4.6)])
        arrow(c, [(x, 2.5), (x, 1.5)], colour=GONE)
    words(c, 2.25, 6.1, "ammonia and air", colour=MASS)
    words(c, 2.25, 1.15, "hot gas", colour=GONE)
    words(c, 2.25, 0.45, "A net as wide as a table.")
    c.circle((6.75, 3.0), 0.95, color=PLATINUM, width=1.2, fill=tint(PLATINUM, 0.35))
    words(c, 6.75, 3.0, "wire")
    for x, y, s, t in ((5.15, 5.8, "NH3", 0), (6.3, 5.2, "O2", 35), (7.5, 5.9, "O2", -20), (8.35, 5.1, "NH3", 60)):
        pt.molecule(c, (x, y), s, r=0.24, turn=t)
    for x, y, s, t in ((5.2, 1.5, "NO", 20), (6.35, 1.25, "H2O", 0), (7.35, 1.45, "H2O", 150), (8.35, 1.6, "NO", -40)):
        pt.molecule(c, (x, y), s, r=0.24, turn=t)
    arrow(c, [(5.2, 4.95), (5.75, 3.75)])
    arrow(c, [(7.6, 2.45), (7.85, 2.0)], colour=GONE)
    words(c, 6.75, 0.45, "They touch the wire and part.")
    words(c, 11.22, 4.75, chem("4NH3 + 5O2"))
    c.arrow((11.22, 4.35), (11.22, 3.6), width=1.2)
    words(c, 11.22, 3.2, chem("4NO + 6H2O"))
    words(c, 11.22, 2.0, "905.5 kJ are set free", colour=ENERGY)
    words(c, 11.22, 0.45, "Every N ends in an NO.")
