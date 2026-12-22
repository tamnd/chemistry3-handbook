"""F3, Chapter 1, fig:val-same-water-in-a-neck. 100.0 g of water at three temperatures in the neck of a flask, to scale."""

from _f3_01 import MEAN, READ, VOLUME, math, tint

from chb.figlib import WIDE, figure

BORE = 10.0                                            # mm, the inner width of the neck
RISE = {t: (v - 100) * 1000 / (math.pi * BORE ** 2 / 4) for t, v in VOLUME.items()}   # mm above the mark
assert {t: f"{h:.1f}" for t, h in RISE.items()} == {10: "0.4", 20: "2.3", 30: "5.6"}
assert f"{RISE[30] - RISE[10]:.1f}" == "5.2" and f"{VOLUME[30] - VOLUME[10]:.2f}" == "0.41"


@figure("f3-01-same-water-in-a-neck", size=(WIDE, 2.6), kind="apparatus",
        alt="Three necks of flasks with the same mark for 100 millilitres. At 10 degrees Celsius the water stands just over the mark, "
            "at 20 degrees 2.3 millimetres over it, and at 30 degrees 5.6 millimetres.")
def same_water_in_a_neck(c):
    for i, (t, h) in enumerate(RISE.items()):
        x = 17.0 * i
        c.polygon([(x, -7), (x + BORE, -7), (x + BORE, h), (x, h)], color=None, fill=tint(READ, 0.6))
        c.segment((x, h), (x + BORE, h), color=READ, width=1.2)
        c.segment((x, -7), (x, 11), width=1.2)
        c.segment((x + BORE, -7), (x + BORE, 11), width=1.2)
        c.text((x + BORE / 2, 13), f"{t} °C", pos="center")
        c.text((x + BORE / 2, -9), f"{VOLUME[t]:.2f} mL", pos="center")
    c.segment((-1.2, 0), (34 + BORE + 1.2, 0), color=MEAN, width=0.9, dash="dashed")
    c.text((34 + BORE + 1.6, 0), "mark, 100 mL", pos="right", gap=0, color=MEAN)
