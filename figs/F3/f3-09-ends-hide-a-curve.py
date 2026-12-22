"""F3, Chapter 9, fig:fit-ends-hide-a-curve. The squares of 10 and 20: five readings at each end, and what lies between."""

from _f3_09 import READ, REST, dots, fit, frame, near, straight

from chb.figlib import FULL, figure

E = [-3, 1, 4, -4, 2]                                                 # made up, small beside the bow, with the sum 0
ENDS = fit([10] * 5 + [20] * 5, [100 + e for e in E] + [400 + e for e in E])
assert sum(E) == 0 and ENDS.b == 30 and ENDS.a == -200 and near(ENDS.at(15) - 225, 25, 9)


@figure("f3-09-ends-hide-a-curve", size=(FULL, 2.5), panels=2, cols=2, kind="graph",
        alt="Left: five made-up points at x = 10 and five at x = 20, with a line through them; nothing looks wrong. Right: the curve "
            "that the points come from hangs below the same line, by 25 in the middle, where nobody took a reading.")
def ends_hide_a_curve(*cs):
    for c, name in zip(cs, ("what you measured", "what you did not"), strict=True):
        f = frame(c, (8, 22), (50, 450), (0, 0, 5.8, 4.2), x="x", y="y", xticks=(10, 15, 20), yticks=(100, 200, 300, 400), xat=50)
        straight(f, ENDS.a, ENDS.b, 8.7, 21.4)
        if name.endswith("not"):
            c.path([f(9 + 0.1 * k, (9 + 0.1 * k) ** 2) for k in range(120)], color=REST, width=1.2, dash="dashed")
            c.segment(f(15, 250), f(15, 225), color=REST, width=2.0)
            c.label(f(15, 232), "25", pos="below right", color=REST, gap=5)
        dots(f, ENDS.x, ENDS.y, color=READ, r=1.8)
        c.caption = name
