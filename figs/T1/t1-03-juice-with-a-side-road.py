"""T1, Chapter 3, Section 5. The juice plant with a side road, solved."""

from _t1 import arrow, dotted_box, page, words
from _t1_03 import block
from _t1_flowsheet import diamond

from chb.figlib import FULL, figure

H = 2.6
M6 = 120 / 0.42
M5 = 1000 - M6
M2 = 0.65 * M5 / 0.53
M3, M4 = 1000 - M2, M2 - M5
assert [f"{v:.1f}" for v in (M6, M5, M4)] == ["285.7", "714.3", "161.7"] and (round(M2), round(M3)) == (876, 124)
assert abs(0.65 * M4 + 0.12 * M3 - 120) < 1e-9


@figure("t1-03-juice-with-a-side-road", size=(FULL, H), kind="drawing",
        alt="Fresh juice, 1000 kg with 12 percent, comes to a point where it parts. 876 kg go to the evaporator, and 124 kg go round it below. The evaporator gives 714.3 kg of water at the top and 161.7 kg of thick juice with 65 percent. Thick juice and side road meet in the mixer, and 285.7 kg with 42 percent leave. A dotted line goes round the whole and cuts three arrows: fresh juice, water and product.")
def way(c):
    page(c, FULL, H)
    y, low = 3.6, 1.5
    p = 3.1
    block(c, 6.2, y, "evaporator", w=2.1)
    block(c, 10.0, y, "mix", w=1.3)
    arrow(c, [(0.2, y), (p, y)])
    arrow(c, [(p, y), (5.15, y)])
    arrow(c, [(p, y), (p, low), (10.0, low), (10.0, y - 0.6)])
    arrow(c, [(7.25, y), (9.35, y)])
    arrow(c, [(6.2, y + 0.6), (6.2, 6.25)], "gone")
    arrow(c, [(10.65, y), (13.2, y)])
    c.circle((p, y), 0.1, fill="ink")
    for n, x, v in ((1, 0.75, y), (2, 4.1, y), (3, 6.2, low), (4, 8.2, y), (5, 6.2, 5.85), (6, 12.75, y)):
        diamond(c, x, v, n)
    for x, v, up, down in ((1.2, y, "1000 kg", "12 percent"), (4.1, y, "876 kg", None), (8.3, y, "161.7 kg", "65 percent"), (12.35, y, "285.7 kg", "42 percent")):
        words(c, x, v + 0.55, up)
        if down:
            words(c, x, v - 0.55, down)
    words(c, 6.65, 5.95, "714.3 kg of water", pos="right")
    words(c, 7.0, low + 0.4, "124 kg go round", pos="right")
    dotted_box(c, 2.4, 0.85, 11.2, 5.1)
    words(c, 6.73, 0.4, "sugar over the line: 120 kg in, 120 kg out", colour="mutedtext")
