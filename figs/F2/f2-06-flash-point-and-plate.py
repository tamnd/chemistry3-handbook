"""F2, Chapter 6, fig:bat-flash-point-and-plate. Flash point and autoignition temperature of five liquids, with a hot plate and a water bath. The values are those of the table in the text (PubChem)."""

from _f2_06 import COLD, HOT, tint

from chb.figlib import FULL, figure

DATA = [("diethyl ether", -45, 160, 180), ("hexane", -22, 225, 225), ("ethanol", 12, 363, 400), ("ethyl acetate", -4, 427, 427), ("acetone", -18, 465, 465)]
PLATE, BATH = 350, 60


@figure("f2-06-flash-point-and-plate", size=(FULL, 2.7), kind="graph",
        alt="A scale of temperature from \u2212100 to 500 °C with a row for each of five liquids. In each row an open ring is the flash point, all of them between \u221245 and 12 °C, "
            "and a filled mark is the temperature at which the vapour catches fire by itself: diethyl ether 160 to 180, hexane 225, ethanol 363 to 400, ethyl "
            "acetate 427, acetone 465. A line at 60 °C is a water bath and lies left of all filled marks. A band that ends at 350 °C is the plate and covers ether and hexane.")
def flash(c):
    c.view(0, 18, 0, 9.2)

    def x(t):
        return 4.4 + (t + 100) / 600 * 13.0
    c.path([(x(PLATE), 1.3), (x(PLATE), 7.6)], width=1.4, color=HOT)
    c.path([(x(20), 1.3), (x(PLATE), 1.3), (x(PLATE), 7.6), (x(20), 7.6)], closed=True, color=None, fill=tint(HOT, 0.9))
    c.segment((x(BATH), 1.3), (x(BATH), 7.6), width=1.4, color=COLD)
    c.text((x(PLATE), 8.3), "hot plate", gap=0, size="small", color=HOT)
    c.text((x(BATH), 8.3), "water bath", gap=0, size="small", color=COLD)
    c.segment((x(-100), 1.3), (x(500), 1.3), width=1.0)
    for t in range(-100, 501, 100):
        c.segment((x(t), 1.3), (x(t), 1.15), width=0.8)
        c.text((x(t), 0.75), str(t).replace("-", "\u2212"), gap=0, size="small")
    c.text((x(200), 0.15), "°C", gap=0, size="small")
    for i, (name, fp, lo, hi) in enumerate(DATA):
        y = 6.9 - 1.15 * i
        c.text((4.1, y), name, pos="left", gap=0, size="small")
        c.segment((x(fp), y), (x(lo), y), width=0.6, color="muted", dash="dashed")
        c.circle((x(fp), y), 0.2, fill="white", width=1.2)
        c.rounded_rect(x(lo) - 0.2, y - 0.2, x(hi) + 0.2, y + 0.2, 0.2, fill=HOT if lo < PLATE else "ink", color=None)
