"""T3, Chapter 3, fig:cta-counted-twice. The product in the middle must not be counted at the second door."""

from _t3 import GREY, MASS, WRONG, arrow, cross, hook, page, says, tint, words
from _t3_03 import bar

from chb.figlib import figure


@figure("t3-03-counted-twice", size=(5.3, 3.0), kind="drawing",
        alt="Above, two boxes: 7.2 kilograms go into step 1, 1.2 kilograms go from step 1 to step 2, 4.8 kilograms of fresh reagents go into step 2, and 1 kilogram leaves. Below, two bars. The sum of the doors is 7.2 and 1.2 and 4.8, together 13.2, with the 1.2 crossed out. The sum at the gate is 7.2 and 4.8, together 12.0.")
def twice(c):
    page(c, 5.3, 3.0)
    for x, t in ((4.0, "step 1"), (8.6, "step 2")):
        c.rounded_rect(x - 0.9, 5.2, x + 0.9, 6.2, 0.12, color="ink", width=1.1, fill=tint(GREY, 0.92))
        words(c, x, 5.7, t)
    arrow(c, [(1.9, 5.7), (3.1, 5.7)])
    words(c, 1.8, 5.7, "7.2 kg", pos="left", colour=MASS)
    arrow(c, [(4.9, 5.7), (7.7, 5.7)])
    words(c, 6.3, 6.0, "1.2 kg", colour=MASS)
    arrow(c, [(8.6, 7.1), (8.6, 6.2)])
    words(c, 8.75, 6.85, "4.8 kg", pos="right", colour=MASS)
    arrow(c, [(9.5, 5.7), (10.7, 5.7)])
    words(c, 10.8, 5.7, "1 kg", pos="right", colour=MASS)
    k, x0 = 0.6, 3.0
    for y, parts, total in ((3.2, (7.2, 1.2, 4.8), "13.2 kg"), (1.6, (7.2, 4.8), "12.0 kg")):
        words(c, x0 - 0.2, y + 0.35, "all doors" if len(parts) == 3 else "the gate", pos="left")
        x = x0
        for m in parts:
            twice_here = m == 1.2
            bar(c, x, y, m * k, 0.7, WRONG if twice_here else MASS)
            words(c, x + m * k / 2, y + (0.98 if twice_here else 0.35), f"{m:.1f}", colour=WRONG if twice_here else "ink")
            if twice_here:
                cross(c, x + m * k / 2, y + 0.35, r=0.24)
            x += m * k
        words(c, x + 0.2, y + 0.35, total, pos="right")
        (cross if len(parts) == 3 else hook)(c, 13.0, y + 0.35)
    says(c, 13.2, 0.4, "our round numbers")
