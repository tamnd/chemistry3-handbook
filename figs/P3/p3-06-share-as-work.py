"""P3, Chapter 6, fig:gib-share-as-work. Heat of the fire and most work for one mole of four fuels."""

from _p3_06 import BIG, HEAT, STOCK, WORK, ce, page, say, tint

from chb.figlib import FULL, figure

H = 3.0
FUELS = (("hydrogen", "H2", 285.83, 237.14), ("methane", "CH4", 890.36, 817.89), ("methanol", "CH3OH", 726.51, 702.36), ("carbon", "C", 393.51, 394.36))
assert [round(100 * w / q, 1) for _, _, q, w in FUELS] == [83.0, 91.9, 96.7, 100.2]


@figure("p3-06-share-as-work", size=(FULL, H), kind="graph",
        alt="Four pairs of bars in kilojoules, heat of the fire and most work. Hydrogen 286 and 237, 83.0 percent. Methane 890 and 818, 91.9 percent. Methanol 727 and 702, 96.7 percent. Carbon 394 and 394, "
            "100.2 percent.")
def share(c):
    page(c, FULL, H)
    y0, k, w = 1.55, 0.0056, 1.05
    c.segment((0.1, y0), (BIG - 0.1, y0), color=STOCK, width=0.9)
    for i, (name, form, q, e) in enumerate(FUELS):
        x = 1.75 + 3.3 * i
        for dx, v, col in ((-0.56, q, HEAT), (0.56, e, WORK)):
            c.polygon([(x + dx - w / 2, y0), (x + dx + w / 2, y0), (x + dx + w / 2, y0 + k * v), (x + dx - w / 2, y0 + k * v)], fill=tint(col, 0.5), color=col, width=0.9)
            say(c, x + dx, y0 + k * v, f"{v:.0f}", col, "above", gap=2)
        say(c, x, 1.15, name)
        say(c, x, 0.7, ce(form), "mutedtext")
        say(c, x, 0.22, rf"{100 * e / q:.1f} \%", WORK)
    say(c, 0.2, 7.2, "heat of the fire, kJ", HEAT, "right", gap=0)
    say(c, 0.2, 6.75, "most work, kJ", WORK, "right", gap=0)
