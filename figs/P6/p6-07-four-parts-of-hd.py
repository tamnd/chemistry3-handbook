"""P6, Chapter 7, fig:keq-four-parts. The four factors of the constant as steps on a line of factors."""

from _p6_07 import ENERGY, FACTOR, FULL, GREY, MANY, MARK, MASSES, MEASURED, ROOM, SMALL, WAY, arrow, floor, k_hd, page, ratio, rot, scale, vib, words

from chb.figlib import figure


@figure("p6-07-four-parts-of-hd", size=(FULL, 2.35), kind="graph",
        alt="A line of factors from 1 to 5. Four arrows, one under the other: mass from 1 to 1.19, turning on to 4.25, shaking stays, floor back to "
            "3.26. A dot at 3.28 is the measured value at 296.8 kelvin.")
def f(c):
    page(c, FULL, 2.35)
    at = scale(c, 3.5, 12.6, 1.05, 0, 0.7, (1, 1.5, 2, 3, 4, 5))
    now, y = 1.0, 5.1
    steps = (("mass", MASSES, WAY), ("turning", ratio(rot, ROOM), MANY), ("shaking", ratio(vib, ROOM), FACTOR), ("floor", floor(ROOM), ENERGY))
    for name, v, color in steps:
        new = now * v
        words(c, 0.4, y, name, pos="right", color=color)
        words(c, 3.2, y, f"× {v:.2f}", pos="left", color=color, size=SMALL)
        c.segment((at(now), y - 0.17), (at(now), y + 0.17), color=color, width=1.2)
        if abs(v - 1) > 1e-3:
            arrow(c, (at(now), y), (at(new), y), color=color, width=1.8)
        else:
            words(c, at(now) + 0.15, y, "nothing to do", pos="right", size=SMALL, color=GREY)
        c.segment((at(new), y), (at(new), y - 0.95 if name != "floor" else 1.05), color=GREY, width=0.6, dash="dashed")
        now, y = new, y - 0.95
    assert abs(now - k_hd(ROOM)) < 1e-9 and f"{now:.2f}" == "3.26"
    words(c, at(now) - 0.15, 1.42, f"$K = {now:.2f}$", pos="left")
    c.circle((at(3.28), 1.05), 0.09, color=MEASURED, fill=MEASURED, width=0.5, layer=MARK)
    words(c, at(now) + 0.2, 1.42, "measured 3.28", pos="right", size=SMALL, color=MEASURED)
    words(c, 8.05, 0.2, "equal steps on this line are equal factors", size=SMALL, color=GREY)
