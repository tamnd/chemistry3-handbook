"""F2, Chapter 6, fig:bat-heat-after-stir. The order of the steps, from the clamp to the cold flask."""

from _f2_06 import COLD, HOT, STEEL, tint

from chb.figlib import FULL, figure


@figure("f2-06-heat-after-stir", size=(FULL, 2.0), kind="drawing",
        alt="A line of time with four bars. The clamp holds from the first moment to the last. The cooling water starts second and ends nearly last. The stirring bar starts third. The heat "
            "starts after somebody has seen the bar turn, and it ends first. Then the bath goes down, and the bar and the water run on until the flask is cool.")
def order(c):
    c.view(0, 18, 0, 6.4)
    rows = (("clamp", 0.0, 1.0, STEEL), ("cooling water", 0.09, 0.93, COLD), ("stirrer", 0.17, 0.88, "#0F6868"), ("heat", 0.30, 0.66, HOT))

    def x(t):
        return 3.6 + 13.8 * t
    for i, (name, lo, hi, colour) in enumerate(rows):
        y = 5.0 - 0.95 * i
        c.rounded_rect(x(lo), y - 0.28, x(hi), y + 0.28, 0.12, fill=tint(colour, 0.35), width=0.8)
        c.text((3.3, y), name, pos="left", gap=0, size="small")
    for t, words, tail in ((0.235, "somebody sees the bar turn", 1.15), (0.70, "the bath goes down", 1.15)):
        c.segment((x(t), 5.4), (x(t), 1.4), width=1.0, dash="dashed")
        c.text((x(t), tail), words, gap=0, size="small")
    c.segment((3.6, 0.55), (17.4, 0.55), width=1.0, arrow="->")
    c.text((3.3, 0.55), "time", pos="left", gap=0, size="small")
