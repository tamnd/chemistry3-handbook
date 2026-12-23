"""S15, Chapter 8, fig:yld-lab-salt-back. The way of the salt in the home lab."""

from _s15 import MARK, STRUT, page, pocket_scale
from _s15_08 import funnel, glass, heap

from chb.figlib import FULL, figure, tint


@figure("s15-08-lab-salt-back", size=(FULL, 2.0), kind="apparatus",
        alt="Four stages with arrows. 1: salt dissolves in a cup of water. 2: the salt water runs through a filter paper that sits over the rim of a second cup. 3: a wide flat plate on a tray, with a label, stands for days, and the water leaves into the air. 4: a heap of dry salt on a pocket scale.")
def f(c):
    page(c, FULL, 2.0)
    glass(c, 1.35, 1.15, 1.6, 1.9, 0.6)
    heap(c, 1.35, 1.18, 1.0, 0.3, k=0.95, dots=8)
    glass(c, 4.4, 1.15, 1.8, 2.0, 0.35)
    c.path([(3.35, 2.95), (3.45, 3.22), (3.6, 3.15), (4.4, 2.1), (5.2, 3.15), (5.35, 3.22), (5.45, 2.95)], width=1.1, color="#A16207")
    for v in (1.98, 1.75):
        c.circle((4.4, v), 0.05, n=10, color=None, fill=tint("#0369A1", 0.2))
    c.rounded_rect(6.5, 1.12, 9.9, 1.27, 0.05, width=0.9, fill=tint("ink", 0.8))
    c.path([(6.8, 1.62), (7.05, 1.3), (9.35, 1.3), (9.6, 1.62)], width=1.3)
    c.path([(6.95, 1.42), (9.45, 1.42)], color="#0369A1", width=1.4)
    for x in (7.35, 8.2, 9.05):
        c.arrow((x, 1.75), (x, 2.45), color="#0369A1", width=0.9, dash="dashed")
    c.text((8.2, 2.75), "water leaves")
    c.path([(7.15, 3.1), (9.25, 3.1), (9.25, 3.95), (7.15, 3.95)], closed=True, width=0.8, fill=tint("#D4A017", 0.85))
    c.text((8.2, 3.7), STRUT + "lab, not food")
    c.text((8.2, 3.33), STRUT + "salt, date")
    y = pocket_scale(c, 12.0, 1.15, "? g", 2.3)
    heap(c, 12.0, y, 1.6, 0.8, k=0.95)
    for a, b in ((2.35, 3.15), (5.6, 6.35), (10.05, 10.75)):
        c.arrow((a, 1.9), (b, 1.9), color=MARK, width=1.5)
    for x, t, u in ((1.35, "1. dissolve", ""), (4.4, "2. filter", ""), (8.2, "3. wait for days", "a plate on a tray"), (12.0, "4. weigh", "")):
        c.text((x, 0.7), STRUT + t)
        if u:
            c.text((x, 0.27), STRUT + u, color="mutedtext")
