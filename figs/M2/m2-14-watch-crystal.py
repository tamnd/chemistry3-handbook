"""M2, Chapter 14, fig:flp-watch. From a watch to a fork to the tetrahedra. Only drawn."""

from _m2_14 import (
    COLD,
    FULL,
    MAIN,
    MARK,
    PALE,
    arrow,
    figure,
    math,
    page,
    quartz,
    say,
    slabs,
    tetrahedra,
    tint,
)


@figure("m2-14-watch-crystal", size=(FULL, 2.5), kind="drawing",
        alt="Left a wrist watch with two hands. In the middle a fork with two arms inside a small can with two wires. Right leaning tetrahedra of quartz. Arrows lead from one to the next.")
def watch(c):
    page(c, FULL, 2.5)
    x, y = 2.3, 3.7
    for s in (-1, 1):
        c.polygon([(x - 0.75, y + s * 1.2), (x + 0.75, y + s * 1.2), (x + 0.6, y + s * 2.35), (x - 0.6, y + s * 2.35)], color="ink", width=0.8, fill=tint("#92400E", 0.6))
    c.circle((x, y), 1.5, color="ink", width=1.4, fill=tint(PALE, 0.8))
    c.circle((x, y), 1.27, color="ink", width=0.6, fill="#FFFFFF")
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((x + 1.07 * math.sin(a), y + 1.07 * math.cos(a)), (x + 1.2 * math.sin(a), y + 1.2 * math.cos(a)), color="ink", width=0.9, layer=MARK)
    for a, r, w in ((60, 0.6, 2.4), (300, 0.9, 1.6)):
        t = math.radians(a)
        c.segment((x, y), (x + r * math.sin(t), y + r * math.cos(t)), color="ink", width=w, layer=MARK)
    say(c, x, 0.75, "a watch", "1 beat in a second")
    x = 6.75
    c.rounded_rect(x - 0.75, 2.1, x + 0.75, 5.6, 0.3, color=PALE, width=1.2, fill=tint(PALE, 0.88))
    fork = [(-0.42, 2.45), (0.42, 2.45), (0.42, 5.2), (0.12, 5.2), (0.12, 3.35), (-0.12, 3.35), (-0.12, 5.2), (-0.42, 5.2)]
    c.polygon([(x + a, b) for a, b in fork], color="ink", width=0.9, fill=tint(COLD, 0.7), layer=MAIN)
    for s in (-1, 1):
        c.segment((x + 0.25 * s, 2.45), (x + 0.25 * s, 1.45), color="ink", width=1.2, layer=MAIN)
        c.path([(x + 0.5 * s, 5.95), (x + 0.95 * s, 5.95)], color=COLD, width=1.2, arrow="<->", layer=MARK)
    say(c, x, 0.75, "a fork of quartz", "32 768 beats in a second")
    slabs(c, tetrahedra(quartz(298), reach=5.4), (11.2, 3.75), 0.28, COLD)
    say(c, 11.2, 0.75, "leaning tetrahedra", "no centre")
    arrow(c, (4.25, 3.7), (5.35, 3.7))
    arrow(c, (8.15, 3.7), (9.15, 3.7))
