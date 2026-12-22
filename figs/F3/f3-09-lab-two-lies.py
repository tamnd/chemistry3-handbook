"""F3, Chapter 9, fig:fit-lab-two-lies. Mass against mark for a true syringe, for marks that are too close, and for a constant loss."""

from _f3_09 import LINE, frame, straight

from chb.figlib import FULL, figure

LIES = [("a true syringe", 0, 1), ("marks too close", 0, 0.7), ("a loss at each fill", -3, 1)]
assert LIES[1][1] + 10 * LIES[1][2] == LIES[2][1] + 10 * LIES[2][2] == 7


@figure("f3-09-lab-two-lies", size=(FULL, 2.3), panels=3, cols=3, kind="graph",
        alt="Three graphs of the mass against the mark. In (a) the line goes from zero to 10 grams at 10 millilitres. In (b) it starts at "
            "zero and is less steep, with 7 grams at 10 millilitres. In (c) it is as steep as the true one but starts at -3 grams, and "
            "has 7 grams at 10 millilitres too. The true line is dashed in (b) and (c).")
def two_lies(*cs):
    for c, (name, a, b) in zip(cs, LIES, strict=True):
        f = frame(c, (0, 10.6), (-3.4, 11), (0, 0, 3.9, 3.7), x="x", y="y", xunit="mL", yunit="g", xticks=(5, 10), yticks=(0, 5, 10),
                  grid=False, xat=0)
        if name != LIES[0][0]:
            straight(f, 0, 1, 0, 10, color="muted", dash="dashed")
        straight(f, a, b, 0, 10, color=LINE)
        f.point(10, a + 10 * b, color=LINE, r=2.4)
        c.caption = name
