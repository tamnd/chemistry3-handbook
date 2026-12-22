"""F3, Chapter 2, fig:usi-pounds-and-kilograms. One block of fuel between a scale in pounds and a scale in kilograms."""

from _f3_02 import GOOD, KG_PER_LB, LATER, ON_BOARD, POINT, POUNDS, tint

from chb.figlib import FULL, figure

U = 18.0 / 16000                                         # drawing units for a pound


@figure("f3-02-pounds-and-kilograms", size=(FULL, 1.75), kind="graph",
        alt="A block of fuel. Above it runs a scale in pounds from 0 to 16,000, and below it a scale in kilograms from 0 to 7000, both with a mark for each thousand. The "
            "block ends at 13,597 on the upper scale and at 6168 on the lower one.")
def pounds_and_kilograms(c):
    end = POUNDS * U
    assert abs(ON_BOARD / KG_PER_LB * U - end) < 1e-9
    c.polygon([(0, 0), (end, 0), (end, 1.2), (0, 1.2)], color=LATER, width=0.9, fill=tint(LATER, 0.75))
    c.text((end / 2, 0.6), "the fuel, 7682 L", pos="center", color=LATER)
    for y, s, stop, unit, colour, k in ((1.45, 1, 16000, "lb", POINT, U), (-0.25, -1, 7000, "kg", GOOD, U / KG_PER_LB)):
        c.segment((0, y), (18.0, y), color=colour, width=0.9)
        for v in range(0, stop + 1, 1000):
            c.segment((v * k, y), (v * k, y + (0.12 if v % 5000 else 0.25) * s), color=colour, width=0.8)
            if v % 5000 == 0:
                c.text((v * k, y + 0.57 * s), f"{v:,}" if v > 9999 else str(v), pos="center", size="footnotesize")
        c.text((18.6, y), unit, pos="right", gap=0, color=colour)
    c.segment((end, -0.25), (end, -1.35), color=GOOD, width=0.9, dash="dashed")
    c.segment((end, 1.45), (end, 2.55), color=POINT, width=0.9, dash="dashed")
    c.text((end, 2.85), "13,597 lb", pos="center", color=POINT)
    c.text((end, -1.65), "6168 kg", pos="center", color=GOOD)
